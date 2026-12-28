"""Chad's own files: import, page-by-page index (with OCR for scanned pages), printed page numbers, and
claim-to-page matching. Everything here runs on the PC with no network and no AI: matching is full-text search.

Rules: imported files start `private` and are copied into the teaching folder under an app-made name. Their text
is kept in the database only, never logged or put in an error message (messages carry counts). Accepted pages become
"See also" entries in a new spec version; a spec is never edited in place.
"""

from __future__ import annotations

import hashlib
import re
import threading
import zipfile
from pathlib import Path

from django.conf import settings
from django.db import connection, transaction
from django.utils import timezone

from core import folders, ocr
from core.models import LibraryDoc, LibraryPage, Lesson, PageMatch
from core.safe_errors import SafeError

KIND_FOLDERS = {"book": "Reference PDFs", "deck": "Old Materials/Decks", "module": "Old Materials/Modules",
                "exam": "Question Bank/Past exams"}
KIND_TYPES = {"book": {"pdf"}, "deck": {"pptx"}, "module": {"pdf", "docx"}, "exam": {"pdf", "docx"}}
MAGIC = {"pdf": b"%PDF-", "pptx": b"PK", "docx": b"PK"}
MAX_UNZIPPED = 500 * 1024 * 1024  # an Office file larger than this unpacked is refused (zip bomb guard)
MAX_RATIO = 200  # nor a member that unpacks to over 200 times its packed size (past the first 1 MB)
MIN_TEXT = 40  # a PDF page with fewer characters than this is treated as scanned and sent to OCR
OCR_DPI = 300
PART_WORDS = 350  # a Word file has no pages: it is indexed in parts of about this many words
TOP_PAGES = 3


# ---------- import ----------


def _check_upload(upload, kind: str) -> str:
    if kind not in KIND_TYPES:
        raise SafeError("Choose what kind of file this is.")
    ext = Path(upload.name or "").suffix.lower().lstrip(".")
    if ext not in KIND_TYPES[kind]:
        allowed = " or ".join(f".{t}" for t in sorted(KIND_TYPES[kind]))
        raise SafeError(f"This kind of file must be {allowed}.")
    if upload.size > settings.LIBRARY_UPLOAD_MAX_BYTES:
        raise SafeError(f"The file is larger than {settings.LIBRARY_UPLOAD_MAX_BYTES // (1024 * 1024)} MB.")
    head = upload.read(5)
    upload.seek(0)
    if not head.startswith(MAGIC[ext]):
        raise SafeError("The file's contents do not match its type.")
    return ext


def _check_office(path: Path) -> None:
    """Unpack every member in chunks and count the real bytes: the sizes a zip declares can lie."""
    too_big = SafeError("This Office file unpacks to an unusually large size, so it was not read.")
    try:
        with zipfile.ZipFile(path) as z:
            if sum(i.file_size for i in z.infolist()) > MAX_UNZIPPED:
                raise too_big
            total = 0
            for info in z.infolist():
                seen = 0
                with z.open(info) as member:
                    while chunk := member.read(1 << 20):
                        seen += len(chunk)
                        total += len(chunk)
                        if total > MAX_UNZIPPED or seen > max(MAX_RATIO * info.compress_size, 1 << 20):
                            raise too_big
    except (zipfile.BadZipFile, zipfile.LargeZipFile, EOFError, OSError) as exc:
        raise SafeError("This Office file is damaged, so it was not read.") from exc


def _free_name(folder: Path, stem: str, ext: str) -> Path:
    path = folder / f"{stem}.{ext}"
    n = 2
    while path.exists():
        path = folder / f"{stem} ({n}).{ext}"
        n += 1
    return path


def import_upload(upload, kind: str, meta: dict) -> LibraryDoc:
    """Copy an upload into the teaching folder and queue its index. meta: title, authors, year, edition,
    publisher, licence, credit, label (typed by Chad)."""
    ext = _check_upload(upload, kind)
    title = (meta.get("title") or "").strip()
    if not title:
        raise SafeError("Give the file a title.")
    folders.ensure_root()
    folder = folders.resolve(KIND_FOLDERS[kind])
    folder.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256()
    work = folder / f".upload-{timezone.now().strftime('%Y%m%d%H%M%S%f')}.part"
    with open(work, "wb") as fh:
        for chunk in upload.chunks():
            digest.update(chunk)
            fh.write(chunk)
    sha = digest.hexdigest()
    try:
        if LibraryDoc.objects.filter(sha256=sha).exists():
            raise SafeError("This file is already in the library.")
        if ext in ("pptx", "docx"):
            _check_office(work)
        path = _free_name(folder, folders.safe_name(title), ext)
        folders._check_length(path)
        work.rename(path)
    finally:
        if work.exists():
            work.unlink()
    rel = path.relative_to(folders.root().resolve()).as_posix()
    doc = LibraryDoc.objects.create(
        kind=kind, file_type=ext, filename=rel, sha256=sha, size=path.stat().st_size, title=title[:300],
        authors=meta.get("authors") or [], year=meta.get("year"), edition=(meta.get("edition") or "")[:40],
        publisher=(meta.get("publisher") or "")[:120], licence=(meta.get("licence") or "All rights reserved")[:80],
        credit=(meta.get("credit") or "")[:300], label=meta.get("label") or "private")
    enqueue_index(doc)
    return doc


def enqueue_index(doc: LibraryDoc) -> None:
    from core.jobs import enqueue

    if doc.status in ("queued", "indexing"):
        from core.models import Job

        if Job.objects.filter(kind="index_library", payload__doc_id=doc.pk, status__in=["queued", "running"]).exists():
            return
    doc.status = "queued"
    doc.save(update_fields=["status"])
    enqueue("index_library", {"doc_id": doc.pk})


# ---------- reading pages ----------


# pdfium is not thread-safe: the web server renders page images on several threads, so every call goes through
# this lock (one process at a time per lock; the worker is its own process with its own copy of pdfium).
PDFIUM_LOCK = threading.Lock()


def render_page(path: Path, number: int, scale: float):
    """PDF page `number` (from 1) as a PIL image."""
    import pypdfium2 as pdfium

    with PDFIUM_LOCK:
        doc = pdfium.PdfDocument(str(path))
        try:
            return doc[number - 1].render(scale=scale).to_pil().copy()  # own copy: the bitmap goes with the doc
        finally:
            doc.close()


def _pdf_pages(path: Path) -> tuple[list[str], list[bool], list[str], int]:
    """Text of each PDF page (OCR for pages with almost no text), whether OCR was used, the PDF's own page labels
    ("" where none), and the number of pages left empty."""
    import pdfplumber
    import pypdfium2 as pdfium

    texts: list[str] = []
    with pdfplumber.open(str(path)) as pdf:
        for page in pdf.pages:
            texts.append(page.extract_text() or "")
    used_ocr = [False] * len(texts)
    empty = 0
    with PDFIUM_LOCK:
        doc = pdfium.PdfDocument(str(path))
        try:
            labels = [doc.get_page_label(i) or "" for i in range(len(doc))]
        finally:
            doc.close()
    for i, text in enumerate(texts):
        if len(text.strip()) >= MIN_TEXT:
            continue
        if not ocr.available():
            empty += 1 if not text.strip() else 0
            continue
        read = ocr.read_image(render_page(path, i + 1, OCR_DPI / 72))
        if len(read.strip()) > len(text.strip()):
            texts[i], used_ocr[i] = read, True
        if not texts[i].strip():
            empty += 1
    return texts, used_ocr, labels, empty


def _deck_pages(path: Path) -> list[str]:
    from pptx import Presentation

    out = []
    for slide in Presentation(str(path)).slides:
        parts = []
        for shape in slide.shapes:
            if shape.has_text_frame:
                parts.append(shape.text_frame.text)
        if slide.has_notes_slide:
            parts.append(slide.notes_slide.notes_text_frame.text)
        out.append("\n".join(p for p in parts if p.strip()))
    return out


def _docx_parts(path: Path) -> list[str]:
    from docx import Document

    parts, current, words = [], [], 0
    for para in Document(str(path)).paragraphs:
        text = para.text.strip()
        if not text:
            continue
        heading = (para.style.name or "").lower().startswith("heading")
        if current and (words >= PART_WORDS or (heading and words > PART_WORDS // 3)):
            parts.append("\n".join(current))
            current, words = [], 0
        current.append(text)
        words += len(text.split())
    if current:
        parts.append("\n".join(current))
    return parts


# ---------- printed page numbers ----------

_ROMAN = re.compile(r"^(?=[ivxlcdm]+$)m{0,3}(cm|cd|d?c{0,3})(xc|xl|l?x{0,3})(ix|iv|v?i{0,3})$")
_ALONE = re.compile(r"^\s*(?:page\s+)?(\d{1,4})\s*$", re.I)
_START = re.compile(r"^\s*(\d{1,4})\s+\S")
_END = re.compile(r"\S\s+(\d{1,4})\s*$")


def _edge_lines(text: str) -> list[str]:
    lines = [ln for ln in text.splitlines() if ln.strip()]
    return lines[:2] + lines[-2:] if len(lines) > 4 else lines


def _numbers(text: str) -> tuple[list[int], str | None]:
    """Page-number candidates in the first and last lines of a page: arabic numbers, and a roman numeral alone."""
    found, roman = [], None
    for ln in _edge_lines(text):
        for rx in (_ALONE, _START, _END):
            m = rx.search(ln)
            if m:
                found.append(int(m.group(1)))
        s = ln.strip().lower()
        if s and _ROMAN.match(s):
            roman = s
    return found, roman


def detect_printed(texts: list[str]) -> tuple[list[str], list[str]]:
    """Printed page numbers from the text: the offset (printed - PDF page) most pages agree on is applied from the
    first page that shows it; earlier pages keep a roman numeral if one stands alone on the page."""
    votes: dict[int, int] = {}
    first: dict[int, int] = {}
    romans: dict[int, str] = {}
    pages_with = 0
    for i, text in enumerate(texts, 1):
        nums, roman = _numbers(text)
        if roman:
            romans[i] = roman
        offsets = {n - i for n in nums}
        if offsets:
            pages_with += 1
        for off in offsets:
            votes[off] = votes.get(off, 0) + 1
            first.setdefault(off, i)
    printed, source = [""] * len(texts), [""] * len(texts)
    if votes:
        off, count = max(votes.items(), key=lambda kv: (kv[1], -abs(kv[0])))
        if count >= max(3, 0.3 * pages_with):
            for i in range(first[off], len(texts) + 1):
                if i + off >= 1:
                    printed[i - 1], source[i - 1] = str(i + off), "detected"
    for i, roman in romans.items():
        if not printed[i - 1]:
            printed[i - 1], source[i - 1] = roman, "detected"
    return printed, source


def printed_numbers(texts: list[str], labels: list[str]) -> tuple[list[str], list[str], str]:
    if any(labels) and labels != [str(i) for i in range(1, len(labels) + 1)]:
        return labels, ["pdf" if x else "" for x in labels], "pdf"
    printed, source = detect_printed(texts)
    if any(printed):
        return printed, source, "detected"
    if any(labels):  # labels 1..n: the PDF says so, though they may just be PDF page numbers
        return labels, ["pdf"] * len(labels), "pdf"
    return printed, source, "none"


def apply_offset(doc: LibraryDoc) -> int:
    """Chad's rule: printed = PDF page + offset from PDF page offset_from on. Returns pages changed."""
    if doc.page_offset is None or not doc.offset_from:
        return 0
    n = 0
    for page in doc.pages.filter(number__gte=doc.offset_from):
        value = page.number + doc.page_offset
        page.printed, page.printed_source = (str(value) if value >= 1 else ""), "manual"
        page.save(update_fields=["printed", "printed_source"])
        n += 1
    return n


# ---------- index ----------


def _fts_delete(page_ids: list[int]) -> None:
    with connection.cursor() as cur:
        for pid in page_ids:
            cur.execute("DELETE FROM library_fts WHERE rowid = %s", [pid])


def index(doc_id: int) -> dict:
    """Read every page of a library file into the index. Re-running replaces the old pages (and their matches)."""
    doc = LibraryDoc.objects.get(pk=doc_id)
    doc.status, doc.message = "indexing", ""
    doc.save(update_fields=["status", "message"])
    path = folders.resolve(doc.filename)
    try:
        ocr_flags: list[bool] = []
        empty = 0
        if doc.file_type == "pdf":
            texts, ocr_flags, labels, empty = _pdf_pages(path)
            printed, source, how = printed_numbers(texts, labels)
        elif doc.file_type == "pptx":
            texts = _deck_pages(path)
            printed, source, how = [f"slide {i}" for i in range(1, len(texts) + 1)], ["detected"] * len(texts), "slides"
        else:
            texts = _docx_parts(path)
            printed, source, how = [""] * len(texts), [""] * len(texts), "none"
    except SafeError:
        doc.status, doc.message = "failed", "OCR failed on a page; see the job for the reason."
        doc.save(update_fields=["status", "message"])
        raise
    except Exception as exc:  # noqa: BLE001 - a damaged file: say so without its contents
        doc.status, doc.message = "failed", "The file could not be read (it may be damaged or protected)."
        doc.save(update_fields=["status", "message"])
        raise SafeError(doc.message) from exc
    ocr_flags = ocr_flags or [False] * len(texts)
    with transaction.atomic():
        _fts_delete(list(doc.pages.values_list("id", flat=True)))
        doc.pages.all().delete()
        rows = LibraryPage.objects.bulk_create([
            LibraryPage(doc=doc, number=i, printed=printed[i - 1][:20], printed_source=source[i - 1],
                        text=texts[i - 1], ocr=ocr_flags[i - 1]) for i in range(1, len(texts) + 1)])
        with connection.cursor() as cur:
            for row in LibraryPage.objects.filter(doc=doc).only("id", "text"):
                cur.execute("INSERT INTO library_fts(rowid, text) VALUES (%s, %s)", [row.pk, row.text])
        doc.pages_total, doc.pages_ocr, doc.pages_empty = len(rows), sum(ocr_flags), empty
        doc.label_source, doc.status, doc.indexed_at = how, "ready", timezone.now()
        missing = sum(1 for t, f in zip(texts, ocr_flags) if len(t.strip()) < MIN_TEXT and not f)
        doc.message = (f"{missing} page(s) look scanned but OCR is not installed." if missing and not ocr.available()
                       else "")
        doc.save()
        apply_offset(doc)
    return {"pages": len(rows), "ocr": sum(ocr_flags), "empty": empty, "labels": how}


def delete(doc: LibraryDoc) -> None:
    """Remove a file from the library index. The file itself stays in the teaching folder."""
    with transaction.atomic():
        _fts_delete(list(doc.pages.values_list("id", flat=True)))
        doc.delete()


# ---------- search and claim matching ----------

STOPWORDS = set("""a an and are as at be been but by can do does for from has have how if in into is it its of on
or so such than that the their them then there these they this to was were what when where which while who why will
with would you your also each other only same both between about over under any all more most very not no""".split())


def query_terms(text: str, limit: int = 12) -> list[str]:
    words = re.findall(r"[A-Za-z][A-Za-z\-]{2,}", text.lower())
    out: list[str] = []
    for w in words:
        w = w.strip("-")
        if len(w) >= 3 and w not in STOPWORDS and w not in out:
            out.append(w)
    return out[:limit]


def search(text: str, kinds: tuple[str, ...] = ("book",), limit: int = TOP_PAGES) -> list[tuple[LibraryPage, float]]:
    """Best pages for a piece of text, by BM25 over the page index. A page must share enough of the text's words
    (see `needed_terms`), so one common word ("every", "force") is not enough to suggest it."""
    terms = query_terms(text)
    if not terms:
        return []
    quoted = ['"' + t.replace('"', "") + '"' for t in terms]
    with connection.cursor() as cur:
        cur.execute("SELECT rowid, bm25(library_fts) FROM library_fts WHERE library_fts MATCH %s "
                    "ORDER BY bm25(library_fts) LIMIT 200", [" OR ".join(quoted)])
        hits = cur.fetchall()
        shared = dict.fromkeys((h[0] for h in hits), 0)
        if hits:
            marks = ",".join(["%s"] * len(shared))
            for q in quoted:  # same tokenizer and stemming as the search itself
                cur.execute(f"SELECT rowid FROM library_fts WHERE library_fts MATCH %s AND rowid IN ({marks})",
                            [q, *shared])
                for (rid,) in cur.fetchall():
                    shared[rid] += 1
    need = needed_terms(len(terms))
    pages = LibraryPage.objects.select_related("doc").in_bulk([h[0] for h in hits if shared[h[0]] >= need])
    out = []
    for pid, score in hits:
        page = pages.get(pid)
        if page and page.doc.kind in kinds and page.doc.status == "ready":
            out.append((page, -float(score)))
            if len(out) == limit:
                break
    return out


def needed_terms(n: int) -> int:
    """How many of a text's n search words a page must contain: all of 1, else at least 2 and about a third."""
    return n if n <= 1 else max(2, -(-n * 3 // 10))


def claim_hash(text: str) -> str:
    return hashlib.sha256(text.strip().encode("utf-8")).hexdigest()


def lesson_claims(lesson: Lesson) -> tuple[str, list[dict]]:
    """The claims to match: from the draft under review, else from the lesson's spec."""
    draft = lesson.drafts.filter(status="ready").first()
    if draft is not None:
        return "draft", [{"id": c["id"], "text": c["text"]} for c in draft.data.get("claims", [])
                         if c.get("status") != "rejected"]
    if lesson.spec:
        return "spec", [{"id": c["id"], "text": c["text"]} for c in lesson.spec.get("claims", [])]
    return "none", []


def suggest(lesson: Lesson) -> dict:
    """Top pages for each claim that has no suggestions for its current text. Decided rows are kept."""
    where, claims = lesson_claims(lesson)
    added = 0
    for c in claims:
        h = claim_hash(c["text"])
        if lesson.page_matches.filter(claim_id=c["id"], claim_hash=h).exists():
            continue
        for rank, (page, score) in enumerate(search(c["text"]), 1):
            PageMatch.objects.get_or_create(lesson=lesson, claim_id=c["id"], claim_hash=h, page=page,
                                            defaults={"rank": rank, "score": score})
            added += 1
    return {"from": where, "claims": len(claims), "added": added}


def decide(match: PageMatch, status: str) -> None:
    if status not in ("suggested", "accepted", "rejected"):
        raise SafeError("Unknown decision.")
    match.status = status
    match.decided_at = timezone.now() if status != "suggested" else None
    if status != "accepted":
        match.checked = ""
    match.save(update_fields=["status", "decided_at", "checked"])


def page_label(page: LibraryPage) -> str:
    return page.printed if page.printed else f"PDF page {page.number}"


def accepted_for(lesson: Lesson, claims: list[dict]) -> dict[str, list[PageMatch]]:
    """Accepted pages per claim id, only where the claim text still matches what was checked."""
    hashes = {c["id"]: claim_hash(c["text"]) for c in claims}
    out: dict[str, list[PageMatch]] = {}
    for m in lesson.page_matches.filter(status="accepted").select_related("page", "page__doc"):
        if hashes.get(m.claim_id) == m.claim_hash:
            out.setdefault(m.claim_id, []).append(m)
    return out


def book_reference(doc: LibraryDoc) -> dict:
    """A reference written by code from the details Chad typed for the file."""
    return {"id": f"lib{doc.pk}", "kind": "book", "authors": doc.authors or [], "year": doc.year,
            "title": doc.title, "edition": doc.edition or None, "publisher": doc.publisher or None, "url": None,
            "label": doc.label, "licence": doc.licence, "credit": doc.credit or doc.licence}


def add_see_also(spec: dict, matches: dict[str, list[PageMatch]]) -> int:
    """Put accepted pages on the spec's claims (as "See also") and their books in its references."""
    refs = {r["id"]: r for r in spec.get("references", [])}
    n = 0
    for claim in spec.get("claims", []):
        extra = []
        for m in matches.get(claim["id"], []):
            ref = book_reference(m.page.doc)
            refs.setdefault(ref["id"], ref)
            item = {"ref": ref["id"], "page": page_label(m.page)}
            if item not in extra:
                extra.append(item)
        if extra:
            claim["see_also"] = extra
            n += len(extra)
        else:
            claim.pop("see_also", None)
    spec["references"] = list(refs.values())
    return n


def inherit_label(lesson: Lesson, matches: dict[str, list[PageMatch]]) -> None:
    """A lesson citing a private (or no_ai) book becomes at least as strict as that book."""
    from privacy_gate.labels import strictest

    label = strictest(lesson.label, *(m.page.doc.label for ms in matches.values() for m in ms))
    if label != lesson.label:
        lesson.label = label
        lesson.save(update_fields=["label", "updated_at"])


def relabel(doc: LibraryDoc) -> int:
    """After a book's label changes: every lesson whose spec cites it gets a spec version with the new label on that
    reference, and the lesson becomes at least as strict as the book. Returns the number of lessons changed."""
    from core.specs import save_spec
    from privacy_gate.labels import strictest

    ref_id = book_reference(doc)["id"]
    changed = 0
    for lesson in Lesson.objects.exclude(spec=None):
        refs = (lesson.spec or {}).get("references", [])
        if not any(r.get("id") == ref_id for r in refs):
            continue
        spec = {**lesson.spec, "references": [{**r, "label": doc.label} if r.get("id") == ref_id else r for r in refs]}
        save_spec(lesson.pk, spec, note=f"label of a cited book changed to {doc.label}")
        lesson.refresh_from_db()
        label = strictest(lesson.label, doc.label)
        if label != lesson.label:
            lesson.label = label
            lesson.save(update_fields=["label", "updated_at"])
        changed += 1
    return changed


def apply_to_spec(lesson: Lesson) -> dict:
    """A new spec version whose claims carry the accepted pages. The old version is kept."""
    from core.specs import save_spec

    if not lesson.spec:
        raise SafeError("This lesson has no slides yet; approve its draft first.")
    spec = dict(lesson.spec)
    spec["claims"] = [dict(c) for c in spec.get("claims", [])]
    accepted = accepted_for(lesson, spec["claims"])
    n = add_see_also(spec, accepted)
    if not n:
        raise SafeError("No accepted pages to add.")
    inherit_label(lesson, accepted)
    row = save_spec(lesson.pk, spec, note=f"added {n} See also page(s)", base_version=lesson.spec_version)
    return {"spec_version": row.version, "pages": n}
