"""What went out, cached replies, and Chad's releases of lesson text."""

from __future__ import annotations

from django.db import models


class OutgoingLog(models.Model):
    """One row per request the gate handled: sent, answered from cache, refused, failed, or held for the quota.
    Field names, labels and sizes only; never the text (it may be private)."""

    STATUSES = [(s, s) for s in ("sending", "sent", "cached", "refused", "failed", "waiting", "released")]

    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    service = models.CharField(max_length=20)  # "gemini"
    kind = models.CharField(max_length=40)  # request type, e.g. "GeminiDraft"
    lesson_id = models.IntegerField(null=True, blank=True)
    status = models.CharField(max_length=10, choices=STATUSES)
    reason = models.CharField(max_length=200, blank=True)  # app-written, no text from the request
    fields = models.JSONField(default=dict)  # {name: {"label": ..., "items": n, "chars": n}}
    bytes_out = models.PositiveIntegerField(default=0)
    bytes_in = models.PositiveIntegerField(default=0)
    http_status = models.PositiveSmallIntegerField(null=True, blank=True)
    model = models.CharField(max_length=60, blank=True)  # Gemini model id, when there is one
    reached = models.BooleanField(default=False)  # it went to the transport: counts against the quota

    class Meta:
        ordering = ["-created_at", "-id"]


class GateCache(models.Model):
    """Every reply, keyed by the exact request. The same request again is answered from here, offline."""

    key = models.CharField(max_length=64, unique=True)  # sha256 of service, path and body
    service = models.CharField(max_length=20)
    reply = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)


class Release(models.Model):
    """Chad's "OK to send" for one lesson: the exact texts (by hash) he allowed to leave the PC."""

    lesson = models.ForeignKey("core.Lesson", on_delete=models.CASCADE, related_name="releases")
    hashes = models.JSONField(default=list)  # sha256 of each released text
    outline_hash = models.CharField(max_length=64)  # the outline the release was made from
    created_at = models.DateTimeField(auto_now_add=True)
    revoked_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]
