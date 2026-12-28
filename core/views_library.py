"""API for the Library screen (Chad's own files), page matches per lesson, and the citation check."""

from __future__ import annotations

import io
import random

from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response

from core import folders, library, ocr
from core.models import LABELS, LibraryDoc, LibraryPage, Lesson, PageMatch
from core.safe_errors import SafeError
from core.views import _valid

NOT_ALLOWED = {"invalid_choice": "Not an allowed value."}  # never echo what was sent
IMAGE_SCALE = 1.6  # page image for the review screen (about 115 dpi)


def doc_row(d: LibraryDoc) -> dict:
    return {"id": d.pk, "kind": d.kind, "file_type": d.file_type, "filename": d.filename, "size": d.size,
            "label": d.label, "title": d.title, "authors": d.authors, "year": d.year, "edition": d.edition,
            "publisher": d.publisher, "licence": d.licence, "credit": d.credit, "page_offset": d.page_offset,
            "offset_from": d.offset_from, "status": d.status, "pages_total": d.pages_total,
            "pages_ocr": d.pages_ocr, "pages_empty": d.pages_empty, "label_source": d.label_source,
            "message": d.message, "created_at": d.created_at.isoformat(),
            "indexed_at": d.indexed_at and d.indexed_at.isoformat(),
            "reference": library.book_reference(d)}


def page_row(p: LibraryPage, text: bool = False) -> dict:
    row = {"id": p.pk, "doc_id": p.doc_id, "number": p.number, "printed": p.printed,
           "printed_source": p.printed_source, "ocr": p.ocr, "chars": len(p.text), "label": library.page_label(p),
           "has_image": p.doc.file_type == "pdf"}
    if text:
        row["text"] = p.text
    return row


class AuthorIn(serializers.Serializer):
    family = serializers.CharField(max_length=80)
    given = serializers.CharField(max_length=80, allow_blank=True)


class DocIn(serializers.Serializer):
    title = serializers.CharField(max_length=300)
    authors = AuthorIn(many=True, required=False)
    year = serializers.IntegerField(min_value=1500, max_value=2100, required=False, allow_null=True)
    edition = serializers.CharField(max_length=40, required=False, allow_blank=True)
    publisher = serializers.CharField(max_length=120, required=False, allow_blank=True)
    licence = serializers.CharField(max_length=80, required=False, allow_blank=True)
    credit = serializers.CharField(max_length=300, required=False, allow_blank=True)
    label = serializers.ChoiceField(choices=[x for x, _ in LABELS], required=False, error_messages=NOT_ALLOWED)


class DocEditIn(DocIn):
    page_offset = serializers.IntegerField(min_value=-2000, max_value=2000, required=False, allow_null=True)
    offset_from = serializers.IntegerField(min_value=1, max_value=20000, required=False, allow_null=True)


def _authors_from_form(raw: str) -> list[dict]:
    """"Hibbeler, Russell C.; Doe, Jane" -> [{"family", "given"}]."""
    out = []
    for part in (raw or "").split(";"):
        family, _, given = part.strip().partition(",")
        if family.strip():
            out.append({"family": family.strip()[:80], "given": given.strip()[:80]})
    return out


@api_view(["GET", "POST"])
def library_docs(request):
    if request.method == "POST":
        upload = request.FILES.get("file")
        if upload is None:
            raise SafeError("Choose a file to add.")
        form = {k: request.data.get(k) for k in ("title", "year", "edition", "publisher", "licence", "credit", "label")}
        form = {k: v for k, v in form.items() if v not in (None, "")}
        meta = _valid(DocIn, {**form, "authors": _authors_from_form(request.data.get("authors", ""))})
        library.import_upload(upload, request.data.get("kind", ""), meta)
    return Response({"docs": [doc_row(d) for d in LibraryDoc.objects.all()], "ocr_available": ocr.available(),
                     "max_mb": settings.LIBRARY_UPLOAD_MAX_BYTES // (1024 * 1024)})


@api_view(["GET", "PUT", "DELETE"])
def library_doc(request, pk: int):
    doc = get_object_or_404(LibraryDoc, pk=pk)
    if request.method == "DELETE":
        library.delete(doc)
        return Response({"deleted": pk})
    if request.method == "PUT":
        body = _valid(DocEditIn, request.data)
        for key, value in body.items():
            setattr(doc, key, value)
        if (doc.page_offset is None) != (doc.offset_from is None):
            raise SafeError("Give both the offset and the PDF page it starts from, or neither.")
        old_label = LibraryDoc.objects.get(pk=pk).label
        doc.save()
        if doc.label != old_label:
            library.relabel(doc)
        if doc.page_offset is not None:
            library.apply_offset(doc)
        else:  # offset removed: read the numbers again from the file
            library.enqueue_index(doc)
    pages = [page_row(p) for p in doc.pages.select_related("doc").all()]
    return Response({"doc": doc_row(doc), "pages": pages})


@api_view(["POST"])
def library_reindex(request, pk: int):
    doc = get_object_or_404(LibraryDoc, pk=pk)
    library.enqueue_index(doc)
    return Response({"doc": doc_row(doc)})


@api_view(["GET"])
def library_page(request, pk: int):
    page = get_object_or_404(LibraryPage.objects.select_related("doc"), pk=pk)
    return Response({"page": page_row(page, text=True), "doc": doc_row(page.doc)})


@api_view(["GET"])
def library_page_image(request, pk: int):
    """The page as a PNG, rendered on this PC from the stored PDF."""
    page = get_object_or_404(LibraryPage.objects.select_related("doc"), pk=pk)
    if page.doc.file_type != "pdf":
        raise SafeError("Only PDF pages have an image.")
    try:
        image = library.render_page(folders.resolve(page.doc.filename), page.number, IMAGE_SCALE)
    except Exception:
        raise SafeError("This page could not be shown. Is the file still in its folder?") from None
    buf = io.BytesIO()
    image.save(buf, format="PNG")
    resp = HttpResponse(buf.getvalue(), content_type="image/png")
    resp["Cache-Control"] = "private, max-age=3600"
    return resp


@api_view(["GET"])
def library_search(request):
    text = (request.query_params.get("q") or "")[:300]
    kinds = tuple(k for k in (request.query_params.get("kinds") or "book,deck,module,exam").split(",")
                  if k in library.KIND_FOLDERS)
    hits = library.search(text, kinds=kinds, limit=20)
    return Response({"hits": [{**page_row(p), "title": p.doc.title, "score": round(s, 3)} for p, s in hits]})


# ---------- page matches for one lesson ----------


def match_row(m: PageMatch) -> dict:
    return {"id": m.pk, "claim_id": m.claim_id, "rank": m.rank, "score": round(m.score, 3), "status": m.status,
            "checked": m.checked, "page": {**page_row(m.page), "title": m.page.doc.title}}


def lesson_pages_view(lesson: Lesson) -> dict:
    where, claims = library.lesson_claims(lesson)
    rows = []
    matches = list(lesson.page_matches.select_related("page", "page__doc"))
    for c in claims:
        h = library.claim_hash(c["text"])
        mine = [match_row(m) for m in matches if m.claim_id == c["id"] and m.claim_hash == h]
        rows.append({**c, "matches": mine, "accepted": sum(1 for m in mine if m["status"] == "accepted")})
    spec_pages = sum(len(c.get("see_also", [])) for c in (lesson.spec or {}).get("claims", []))
    return {"lesson": {"id": lesson.pk, "week": lesson.week, "title": lesson.title, "course_id": lesson.course_id,
                       "spec_version": lesson.spec_version, "label": lesson.label},
            "from": where, "claims": rows, "books": LibraryDoc.objects.filter(kind="book", status="ready").count(),
            "spec_pages": spec_pages}


@api_view(["GET", "POST"])
def lesson_pages(request, pk: int):
    """GET the claims with their suggested pages; POST finds pages for claims that have none yet."""
    lesson = get_object_or_404(Lesson, pk=pk)
    if request.method == "POST":
        library.suggest(lesson)
    return Response(lesson_pages_view(lesson))


@api_view(["POST"])
def lesson_pages_apply(request, pk: int):
    lesson = get_object_or_404(Lesson, pk=pk)
    result = library.apply_to_spec(lesson)
    return Response({**lesson_pages_view(lesson), "applied": result})


class DecideIn(serializers.Serializer):
    status = serializers.ChoiceField(choices=["suggested", "accepted", "rejected"], required=False,
                                     error_messages=NOT_ALLOWED)
    checked = serializers.ChoiceField(choices=["", "right", "wrong"], required=False, error_messages=NOT_ALLOWED)


@api_view(["PUT"])
def page_match(request, pk: int):
    m = get_object_or_404(PageMatch.objects.select_related("page", "page__doc"), pk=pk)
    body = _valid(DecideIn, request.data)
    if "status" in body:
        library.decide(m, body["status"])
    if "checked" in body:
        if m.status != "accepted":
            raise SafeError("Only an accepted page can be checked.")
        m.checked = body["checked"]
        m.save(update_fields=["checked"])
    return Response({"match": match_row(m)})


# ---------- citation check (Phase 6 acceptance) ----------

SAMPLE = 20


@api_view(["GET"])
def citation_check(request):
    """A fixed random sample of accepted citations (same sample until more are accepted), for Chad to check."""
    accepted = list(PageMatch.objects.filter(status="accepted").select_related("page", "page__doc", "lesson")
                    .order_by("pk"))
    rng = random.Random(len(accepted))
    sample = rng.sample(accepted, min(SAMPLE, len(accepted)))
    rows = []
    for m in sorted(sample, key=lambda x: x.pk):
        _, claims = library.lesson_claims(m.lesson)
        text = next((c["text"] for c in claims if c["id"] == m.claim_id), "")
        rows.append({**match_row(m), "claim_text": text, "lesson": {"id": m.lesson_id, "title": m.lesson.title,
                                                                    "week": m.lesson.week}})
    return Response({"accepted": len(accepted), "sample": rows, "target": SAMPLE,
                     "right": sum(1 for r in rows if r["checked"] == "right"),
                     "wrong": sum(1 for r in rows if r["checked"] == "wrong")})
