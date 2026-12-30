"""Courses, lessons, spec versions, output files and background jobs."""

from __future__ import annotations

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

LABELS = [("open", "open"), ("private", "private"), ("no_ai", "no_ai")]


class Course(models.Model):
    name = models.CharField(max_length=120)  # "Engineering Mechanics - Statics"
    code = models.CharField(max_length=40, blank=True)  # "Statics" (shown in slide footers)
    term = models.CharField(max_length=60)  # "2026-2027 Sem 2"
    minutes_per_class = models.PositiveIntegerField(default=180, validators=[MinValueValidator(30)])
    instructor = models.CharField(max_length=120, blank=True)  # shown on exam headers
    weeks = models.PositiveSmallIntegerField(default=18, validators=[MinValueValidator(1), MaxValueValidator(18)])
    split = models.JSONField(default=list, blank=True)  # [{"part", "minutes", "slides"}]; empty = section 7 default
    folder = models.CharField(max_length=400, unique=True)  # relative to the teaching root; fixed at creation
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name", "term"]
        constraints = [models.UniqueConstraint(fields=["name", "term"], name="course_name_term")]


class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.PROTECT, related_name="lessons")
    week = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(18)])
    title = models.CharField(max_length=200)
    folder = models.CharField(max_length=400, unique=True)  # relative to the teaching root; fixed at creation
    label = models.CharField(max_length=10, choices=LABELS, default="private")  # new items start private
    spec = models.JSONField(null=True, blank=True)  # current lesson spec (engine.spec.Lesson)
    spec_version = models.PositiveIntegerField(default=0)  # 0 = no spec yet
    # Outline from the approved syllabus: {"outcomes", "subtopics", "sections", "problems", "source"}.
    outline = models.JSONField(null=True, blank=True)
    outline_revision = models.PositiveIntegerField(default=0)  # bumps on every save; a stale save is refused
    outline_approved_at = models.DateTimeField(null=True, blank=True)
    outline_approved_hash = models.CharField(max_length=64, blank=True)  # the exact outline (and title) approved
    for_sale = models.BooleanField(default=False)  # Chad means to sell this material: warn on NC sources
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["course", "week"]
        constraints = [models.UniqueConstraint(fields=["course", "week"], name="lesson_course_week")]


class SpecVersion(models.Model):
    """Every saved spec is kept, so any output can be traced to the spec it came from."""

    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="spec_versions")
    version = models.PositiveIntegerField()
    spec = models.JSONField()
    note = models.CharField(max_length=200)  # app-written, e.g. "imported", "edited slide k03"
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["lesson", "-version"]
        constraints = [models.UniqueConstraint(fields=["lesson", "version"], name="spec_lesson_version")]


class OutputFile(models.Model):
    """One generated file. Its hash tells whether the user edited it since; generated files are never overwritten."""

    KINDS = [("slides", "Slides"), ("exam", "Exam"), ("key", "Answer key"), ("quiz", "Quiz"), ("quiz_key", "Quiz key"),
             ("tos", "Table of specifications"), ("moodle", "Moodle XML"), ("forms", "Google Forms script"), ("videos", "Videos page")]

    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, null=True, blank=True, related_name="outputs")
    exam = models.ForeignKey("Exam", on_delete=models.CASCADE, null=True, blank=True, related_name="outputs")
    set_label = models.CharField(max_length=5, blank=True)  # "A", "B" for exam files
    kind = models.CharField(max_length=20, choices=KINDS)
    version = models.PositiveIntegerField()
    filename = models.CharField(max_length=200)
    sha256 = models.CharField(max_length=64)
    size = models.PositiveBigIntegerField()
    spec_version = models.PositiveIntegerField()
    slide_count = models.PositiveIntegerField(default=0)
    checks = models.JSONField(default=list)  # static-check problems at build time (slide numbers only)
    created_at = models.DateTimeField(auto_now_add=True)
    approved_at = models.DateTimeField(null=True, blank=True)
    approved_sha256 = models.CharField(max_length=64, blank=True)  # the exact bytes that were approved
    # quiz files: the items exactly as built (choices, keys, numbers, final wording), so exports match the paper quiz
    record = models.JSONField(default=dict, blank=True)
    released_at = models.DateTimeField(null=True, blank=True)  # quiz marked "OK to release" (Google Forms only)

    class Meta:
        ordering = ["lesson", "kind", "-version"]
        constraints = [
            models.UniqueConstraint(fields=["lesson", "kind", "version"], name="output_version"),
            models.UniqueConstraint(fields=["exam", "kind", "set_label", "version"], name="exam_output_version"),
        ]


class SyllabusImport(models.Model):
    """One uploaded syllabus (or a table started by hand): the rows as read, and the rows as Chad corrected them."""

    TYPES = [("docx", "Word"), ("pdf", "PDF"), ("manual", "Typed in")]

    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="syllabi")
    version = models.PositiveIntegerField()
    file_type = models.CharField(max_length=10, choices=TYPES)
    filename = models.CharField(max_length=200, blank=True)  # stored copy in "00 Syllabus"; never the upload's name
    sha256 = models.CharField(max_length=64, blank=True)
    size = models.PositiveBigIntegerField(default=0)
    label = models.CharField(max_length=10, choices=LABELS, default="private")
    parsed = models.JSONField(default=list)  # rows exactly as the reader gave them (to count corrections)
    rows = models.JSONField(default=list)  # rows now, after Chad's edits
    notes = models.JSONField(default=list)  # what the reader did, in counts only
    revision = models.PositiveIntegerField(default=0)  # bumps on every save; a stale save is refused
    created_at = models.DateTimeField(auto_now_add=True)
    approved_at = models.DateTimeField(null=True, blank=True)
    approved_hash = models.CharField(max_length=64, blank=True)  # rows (and weeks, minutes) that were approved
    applied = models.JSONField(default=dict)  # what approval did to the lessons, by week numbers

    class Meta:
        ordering = ["course", "-version"]
        constraints = [models.UniqueConstraint(fields=["course", "version"], name="syllabus_course_version")]


class Source(models.Model):
    """A source with its licence record. Web sources come only from the open-source domains (privacy_gate)."""

    url = models.URLField(max_length=500, unique=True)
    domain = models.CharField(max_length=120)
    title = models.CharField(max_length=300)
    publisher = models.CharField(max_length=120)
    licence = models.CharField(max_length=80)  # "CC BY 4.0"
    licence_note = models.CharField(max_length=200, blank=True)  # e.g. "check the page: LibreTexts licences vary"
    credit = models.CharField(max_length=300)  # the credit line printed with reused material
    noncommercial = models.BooleanField(default=False)  # NC licence: warn if used in material marked for sale
    label = models.CharField(max_length=10, choices=LABELS, default="private")  # new sources start private
    excerpt = models.TextField(blank=True)  # the search snippet the draft was given
    retrieved_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["publisher", "title"]


class Draft(models.Model):
    """A Gemini draft of one lesson's concept slides and claims, waiting for Chad's review."""

    STATUSES = [(s, s) for s in ("drafting", "waiting", "ready", "approved", "failed")]

    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="drafts")
    status = models.CharField(max_length=10, choices=STATUSES, default="drafting")
    outline_hash = models.CharField(max_length=64)  # the approved outline it was drafted from
    requests_used = models.PositiveSmallIntegerField(default=0)  # Gemini requests sent (cached replies not counted)
    parts_done = models.PositiveSmallIntegerField(default=0)
    parts_total = models.PositiveSmallIntegerField(default=0)
    sources = models.ManyToManyField(Source, blank=True)
    data = models.JSONField(default=dict)  # {"slides": [...], "claims": [...], "summary": [...]}
    flags = models.JSONField(default=list)  # app-written checks: numbers, unknown sources, missing parts
    revision = models.PositiveIntegerField(default=0)
    message = models.CharField(max_length=300, blank=True)  # app-written status, e.g. "waiting for the quota"
    created_at = models.DateTimeField(auto_now_add=True)
    approved_at = models.DateTimeField(null=True, blank=True)
    spec_version = models.PositiveIntegerField(default=0)  # the spec made from it

    class Meta:
        ordering = ["-created_at"]


class Job(models.Model):
    STATUSES = [("queued", "queued"), ("running", "running"), ("done", "done"), ("failed", "failed"),
                ("waiting", "waiting")]

    kind = models.CharField(max_length=40)
    payload = models.JSONField(default=dict)  # ids and flags only, never lesson text
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, null=True, blank=True, related_name="jobs")
    status = models.CharField(max_length=10, choices=STATUSES, default="queued", db_index=True)
    attempts = models.PositiveSmallIntegerField(default=0)
    result = models.JSONField(default=dict)
    error = models.CharField(max_length=600, blank=True)  # safe message only (core.safe_errors)
    where = models.CharField(max_length=600, blank=True)  # code location of a failure, no message text
    created_at = models.DateTimeField(auto_now_add=True)
    started_at = models.DateTimeField(null=True, blank=True)
    finished_at = models.DateTimeField(null=True, blank=True)
    run_after = models.DateTimeField(null=True, blank=True)  # "waiting" jobs start again after this time

    class Meta:
        ordering = ["-created_at"]


class TemplateSignoff(models.Model):
    """Chad's sign-off of a problem template, tied to the code fingerprint it was given for."""

    template_id = models.CharField(max_length=60, unique=True)
    approved_at = models.DateTimeField(null=True, blank=True)
    fingerprint = models.CharField(max_length=64, blank=True)


class Exam(models.Model):
    KINDS = [("Midterm", "Midterm"), ("Final", "Final")]
    FORMATS = [("mc", "Multiple choice per part"), ("solve", "Show your solution")]

    course = models.ForeignKey(Course, on_delete=models.PROTECT, related_name="exams")
    name = models.CharField(max_length=80)  # "Midterm", used in file names
    kind = models.CharField(max_length=10, choices=KINDS)  # folder under 02 Exams
    title = models.CharField(max_length=120)  # "Midterm Examination", printed on the paper
    fmt = models.CharField(max_length=10, choices=FORMATS, default="mc")
    items = models.JSONField()  # [{"template": id, "count": n, "points": p}]
    seed = models.PositiveBigIntegerField()
    folder = models.CharField(max_length=400)  # relative to the teaching root
    sets = models.JSONField(default=dict)  # last build: {"A": [...], "B": [...]} (engine.exams.sets.set_record)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["course", "-created_at"]
        constraints = [models.UniqueConstraint(fields=["course", "name"], name="exam_course_name")]


class ProblemUse(models.Model):
    """A problem (template + numbers) placed in an exam, so later exams can skip it."""

    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="problem_uses")
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name="problem_uses")
    key = models.CharField(max_length=300)  # engine.exams.sets.param_key
    set_label = models.CharField(max_length=5)
    created_at = models.DateTimeField(auto_now_add=True)

class LibraryDoc(models.Model):
    """One of Chad's own files (textbook PDF, old deck, module, past exam), copied into the teaching folder and
    indexed page by page. Private by default; its text never leaves the PC and is never logged."""

    KINDS = [("book", "Textbook PDF"), ("deck", "Old deck"), ("module", "Module"), ("exam", "Past exam")]
    STATUSES = [(s, s) for s in ("queued", "indexing", "ready", "failed")]

    kind = models.CharField(max_length=10, choices=KINDS)
    file_type = models.CharField(max_length=5)  # pdf, pptx, docx
    filename = models.CharField(max_length=400)  # relative to the teaching root; never the upload's name
    sha256 = models.CharField(max_length=64, unique=True)
    size = models.PositiveBigIntegerField()
    label = models.CharField(max_length=10, choices=LABELS, default="private")
    # Book details typed by Chad, so code can write the reference (never a language model).
    title = models.CharField(max_length=300)
    authors = models.JSONField(default=list, blank=True)  # [{"family", "given"}]
    year = models.PositiveSmallIntegerField(null=True, blank=True)
    edition = models.CharField(max_length=40, blank=True)
    publisher = models.CharField(max_length=120, blank=True)
    licence = models.CharField(max_length=80, default="All rights reserved")
    credit = models.CharField(max_length=300, blank=True)
    # Printed page numbers: offset rule set by Chad (printed = PDF page + offset, from PDF page offset_from on).
    page_offset = models.IntegerField(null=True, blank=True)
    offset_from = models.PositiveIntegerField(null=True, blank=True)
    status = models.CharField(max_length=10, choices=STATUSES, default="queued")
    pages_total = models.PositiveIntegerField(default=0)
    pages_ocr = models.PositiveIntegerField(default=0)  # pages read by OCR
    pages_empty = models.PositiveIntegerField(default=0)  # pages with no text even after OCR (or OCR missing)
    label_source = models.CharField(max_length=20, blank=True)  # pdf, detected, manual, none
    message = models.CharField(max_length=300, blank=True)  # app-written, counts only
    created_at = models.DateTimeField(auto_now_add=True)
    indexed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["kind", "title"]


class LibraryPage(models.Model):
    """One page (PDF page, slide, or part of a Word file). The text is searched through the library_fts table."""

    doc = models.ForeignKey(LibraryDoc, on_delete=models.CASCADE, related_name="pages")
    number = models.PositiveIntegerField()  # 1-based PDF page / slide / part
    printed = models.CharField(max_length=20, blank=True)  # the page number printed on the page, "" if unknown
    printed_source = models.CharField(max_length=10, blank=True)  # pdf, detected, offset, manual
    text = models.TextField(blank=True)
    ocr = models.BooleanField(default=False)

    class Meta:
        ordering = ["doc", "number"]
        constraints = [models.UniqueConstraint(fields=["doc", "number"], name="library_page_number")]


class PageMatch(models.Model):
    """A page suggested for one claim of a lesson, and Chad's decision. Keyed by the claim's text hash, so a
    changed claim needs new suggestions."""

    STATUSES = [(s, s) for s in ("suggested", "accepted", "rejected")]

    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="page_matches")
    claim_id = models.CharField(max_length=40)
    claim_hash = models.CharField(max_length=64)
    page = models.ForeignKey(LibraryPage, on_delete=models.CASCADE, related_name="matches")
    rank = models.PositiveSmallIntegerField()  # 1 = best
    score = models.FloatField()
    status = models.CharField(max_length=10, choices=STATUSES, default="suggested")
    decided_at = models.DateTimeField(null=True, blank=True)
    checked = models.CharField(max_length=10, blank=True)  # Chad's citation check: "", "right", "wrong"

    class Meta:
        ordering = ["lesson", "claim_id", "rank"]
        constraints = [models.UniqueConstraint(fields=["lesson", "claim_id", "claim_hash", "page"],
                                               name="page_match_unique")]


class ConceptQuestion(models.Model):
    """A conceptual multiple-choice question drafted by the offline model from a lesson's text. The model only
    proposes the key; nothing is usable until Chad keeps it (with the key he confirms)."""

    STATUSES = [("draft", "draft"), ("kept", "kept"), ("rejected", "rejected")]
    REASONS = [("", ""), ("wrong key", "wrong key"), ("two right answers", "two right answers"),
               ("unclear", "unclear"), ("too easy", "too easy"), ("off topic", "off topic"),
               ("not conceptual", "not conceptual"), ("duplicate", "duplicate")]

    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="concept_questions")
    stem = models.TextField()
    choices = models.JSONField()  # exactly 4 strings
    proposed = models.PositiveSmallIntegerField()  # the model's key (0-3), never trusted on its own
    why = models.TextField(blank=True)  # the model's one-line reason
    answer = models.PositiveSmallIntegerField(null=True, blank=True)  # the key Chad confirmed when keeping it
    label = models.CharField(max_length=10, choices=LABELS, default="private")  # inherits the lesson's label
    model = models.CharField(max_length=40)
    seed = models.IntegerField(default=1)
    spec_version = models.PositiveIntegerField(default=0)  # the lesson text it came from
    status = models.CharField(max_length=10, choices=STATUSES, default="draft", db_index=True)
    reason = models.CharField(max_length=30, choices=REASONS, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    decided_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["lesson", "created_at", "id"]


class TableOfSpecs(models.Model):
    """Chad's inputs for one table of specifications (topics with hours, items, points, difficulty split). The
    filled table is computed by engine.tos; each saved Word copy is listed in `files`, never overwritten."""

    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="tables_of_specs")
    name = models.CharField(max_length=80)  # "Midterm", used in the file name
    topics = models.JSONField()  # [{"lesson_id", "name", "hours"}]
    total_items = models.PositiveIntegerField()
    total_points = models.FloatField()
    split = models.JSONField()  # {"easy": 30, "average": 50, "difficult": 20}
    files = models.JSONField(default=list)  # [{"version", "filename", "sha256"}]
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["course", "-updated_at"]
        constraints = [models.UniqueConstraint(fields=["course", "name"], name="tos_course_name")]


class VideoSearch(models.Model):
    """Search words Chad confirmed for a lesson's YouTube suggestions: the only lesson-related text that goes out."""

    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="video_searches")
    query = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    sent_at = models.DateTimeField(null=True, blank=True)  # set once: a search row is used for one request only
    found = models.JSONField(null=True, blank=True)  # video ids YouTube returned (recorded by privacy_gate.youtube)

    class Meta:
        ordering = ["-created_at"]


class VideoSuggestion(models.Model):
    """A YouTube video found for a lesson. Not accepted within 30 days: deleted (YouTube API terms)."""

    STATUSES = [("suggested", "Suggested"), ("accepted", "Accepted"), ("rejected", "Rejected")]

    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="videos")
    search = models.ForeignKey(VideoSearch, on_delete=models.SET_NULL, null=True, blank=True)
    video_id = models.CharField(max_length=20)
    title = models.CharField(max_length=300)
    channel = models.CharField(max_length=200)
    seconds = models.PositiveIntegerField(default=0)
    embeddable = models.BooleanField(default=True)
    status = models.CharField(max_length=10, choices=STATUSES, default="suggested")
    fetched_at = models.DateTimeField()  # when YouTube last gave these details
    decided_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["lesson", "id"]
        constraints = [models.UniqueConstraint(fields=["lesson", "video_id"], name="video_lesson_id")]
