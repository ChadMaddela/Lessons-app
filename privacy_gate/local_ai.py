"""Offline AI: Ollama on this PC (127.0.0.1:11434) and nothing else.

ask(task) takes one LocalTask and returns the model's JSON reply. Refused: a model not on the allowed list, a task
kind this app does not define, an instruction that is not that task's fixed text, and any text labelled no_ai (no AI
at all, offline included). Private text may go to the local model: it never leaves the PC. The host is fixed here,
not read from OLLAMA_HOST, so a setting cannot point it elsewhere. Every call is logged with field names, labels and
sizes only, never the text. Replies are cached by the exact request, so the same request with the same seed is
answered from the cache.
"""

from __future__ import annotations

import hashlib
import http.client
import json
import time
from dataclasses import dataclass

from core.safe_errors import SafeError
from privacy_gate.labels import LABELS, Text, strictest

HOST, PORT = "127.0.0.1", 11434
OLLAMA_MODELS = ("qwen3.5:4b", "qwen3.5:9b")  # ollama.com/library/qwen3.5, Apache-2.0; checked 2026-12-28
TIMEOUT = 600  # seconds; the 9B model on a laptop can be slow
MAX_REPLY = 2 * 1024 * 1024
MAX_INPUT_CHARS = 24_000

REWORD = (
    "Rewrite the scenario of this engineering problem in fresh, plain words for first-year students. Keep every "
    "number, unit, symbol and given exactly as written, and do not add, drop or change any quantity. Do not solve "
    "it. Reply with JSON: {\"text\": \"...\"}."
)
CONCEPTUAL = (
    "Write conceptual multiple-choice questions on the lesson text below, for students meeting the topic for the "
    "first time. Each question tests understanding, not calculation: no numbers to compute. Give four short "
    "choices, exactly one of them correct, and the other three common student misconceptions. Say which choice you "
    "think is correct and why in one sentence; a teacher checks every key. Reply with JSON only."
)

REWORD_SCHEMA = {"type": "object", "properties": {"text": {"type": "string"}}, "required": ["text"]}
CONCEPTUAL_SCHEMA = {
    "type": "object",
    "properties": {"questions": {"type": "array", "items": {
        "type": "object",
        "properties": {"stem": {"type": "string"},
                       "choices": {"type": "array", "items": {"type": "string"}, "minItems": 4, "maxItems": 4},
                       "answer": {"type": "integer", "minimum": 0, "maximum": 3},
                       "why": {"type": "string"}},
        "required": ["stem", "choices", "answer", "why"]}}},
    "required": ["questions"],
}
# task kind -> (fixed instruction, reply schema)
TASKS = {"reword": (REWORD, REWORD_SCHEMA), "conceptual": (CONCEPTUAL, CONCEPTUAL_SCHEMA)}


class LocalRefused(SafeError):
    pass


class LocalError(SafeError):
    pass


@dataclass(frozen=True)
class LocalTask:
    kind: str  # a key of TASKS
    model: str  # one of OLLAMA_MODELS
    instruction: Text  # TASKS[kind][0], as app text
    inputs: tuple[Text, ...]  # the material, each with its label
    lesson_id: int | None = None  # for the log only
    count: int = 1  # how many items to ask for (conceptual questions)
    seed: int = 1
    temperature: float = 0.2


def task(kind: str, model: str, inputs: tuple[Text, ...], **extra) -> LocalTask:
    return LocalTask(kind=kind, model=model, instruction=Text(TASKS[kind][0], "open", "app") if kind in TASKS
                     else Text("", "open", "app"), inputs=inputs, **extra)


def check(t: LocalTask) -> str:
    """The strictest label of the task's text, after every check passes. Raises LocalRefused."""
    if type(t) is not LocalTask:
        raise LocalRefused("This kind of request is not allowed.")
    if type(t.kind) is not str or t.kind not in TASKS:
        raise LocalRefused("That task is not one this app defines.")
    if type(t.model) is not str or t.model not in OLLAMA_MODELS:
        raise LocalRefused("That model is not on the allowed list.")
    if t.instruction != Text(TASKS[t.kind][0], "open", "app") or type(t.instruction) is not Text:
        raise LocalRefused("The instruction is not the app's own for this task.")
    if type(t.inputs) is not tuple or not 1 <= len(t.inputs) <= 40:
        raise LocalRefused("The task has no material, or too much.")
    for x in t.inputs:
        if type(x) is not Text or any(type(v) is not str for v in (x.value, x.label, x.origin)):
            raise LocalRefused("The task has a value of the wrong type.")
        if x.label not in LABELS or x.label == "no_ai":
            raise LocalRefused("The task holds text labelled no_ai.")
    if sum(len(x.value) for x in t.inputs) > MAX_INPUT_CHARS:
        raise LocalRefused("The task's material is too long.")
    if type(t.count) is not int or not 1 <= t.count <= 20 or type(t.seed) is not int:
        raise LocalRefused("The task has a value out of range.")
    if type(t.temperature) is not float or not 0.0 <= t.temperature <= 1.5:
        raise LocalRefused("The task has a value out of range.")
    return strictest(*(x.label for x in t.inputs))


def body(t: LocalTask) -> dict:
    instruction, schema = TASKS[t.kind]
    material = "\n\n".join(x.value for x in t.inputs)
    ask_for = f"\n\nWrite {t.count} question(s)." if t.kind == "conceptual" else ""
    return {"model": t.model, "stream": False, "think": False, "format": schema, "keep_alive": "10m",
            "options": {"temperature": t.temperature, "seed": t.seed, "num_ctx": 8192},
            "messages": [{"role": "system", "content": instruction + "\nJSON schema: " + json.dumps(schema)},
                         {"role": "user", "content": material + ask_for}]}


def ask(t: LocalTask) -> dict:
    """{"reply": <the JSON object>, "seconds", "tokens", "tokens_per_second", "cached"}."""
    from privacy_gate.models import GateCache

    k = getattr(t, "kind", None)
    kind = f"Local:{k}" if type(k) is str and k in TASKS else "Local:?"  # never log a crafted kind
    try:
        label = check(t)
    except LocalRefused as exc:
        _log(kind, t, "refused", str(exc))
        raise
    raw = json.dumps(body(t), sort_keys=True, ensure_ascii=False).encode("utf-8")
    key = hashlib.sha256(b"ollama|/api/chat|" + raw).hexdigest()
    hit = GateCache.objects.filter(key=key).first()
    if hit is not None and not (isinstance(hit.reply, dict) and isinstance(hit.reply.get("reply"), dict)
                                and _shape_ok(t.kind, hit.reply["reply"])):
        hit.delete()  # a bad reply stored before the shape check: ask again
        hit = None
    if hit is not None:
        _log(kind, t, "cached", "", label=label)
        return {**hit.reply, "cached": True}
    row = _log(kind, t, "sending", "", label=label, bytes_out=len(raw))
    started = time.perf_counter()
    try:
        status, data = _post(raw)
    except Exception as exc:  # noqa: BLE001 - logged by type only
        _finish(row, "failed", f"Could not reach Ollama ({type(exc).__name__}).")
        raise LocalError("Ollama is not answering on this PC. Is it running?") from None
    if status != 200:
        _finish(row, "failed", f"Ollama answered with an error ({status}).", status, len(data))
        raise LocalError(f"Ollama answered with an error ({status}). Is the model downloaded?")
    try:
        reply = _parse(data)
        if not _shape_ok(t.kind, reply["reply"]):
            raise LocalError("Ollama's reply did not have the fields that were asked for, so it was not kept.")
    except LocalError as exc:
        _finish(row, "failed", str(exc), status, len(data))
        raise
    _finish(row, "sent", "", status, len(data))
    reply["seconds"] = round(time.perf_counter() - started, 2)
    GateCache.objects.create(key=key, service="ollama", reply=reply)
    return {**reply, "cached": False}


def _shape_ok(kind: str, reply: dict) -> bool:
    """The top-level shape of the task's schema: only such replies are cached (a bad one would stick)."""
    if kind == "reword":
        return isinstance(reply.get("text"), str)
    return isinstance(reply.get("questions"), list)


def _post(raw: bytes) -> tuple[int, bytes]:
    """One HTTP POST to Ollama on this PC. Tests replace this function."""
    conn = http.client.HTTPConnection(HOST, PORT, timeout=TIMEOUT)
    try:
        conn.request("POST", "/api/chat", body=raw, headers={"Content-Type": "application/json"})
        resp = conn.getresponse()
        data = resp.read(MAX_REPLY + 1)
    finally:
        conn.close()
    if len(data) > MAX_REPLY:
        raise LocalError("Ollama's reply was too large.")
    return resp.status, data


def _parse(data: bytes) -> dict:
    try:
        top = json.loads(data.decode("utf-8"))
        content = json.loads((top.get("message") or {}).get("content") or "")
    except (UnicodeDecodeError, json.JSONDecodeError, AttributeError):
        raise LocalError("Ollama's reply was not the JSON that was asked for.") from None
    if not isinstance(content, dict) or top.get("done") is not True:
        raise LocalError("Ollama's reply was cut off or empty, so it was not kept.")
    tokens = int(top.get("eval_count") or 0)
    eval_s = (top.get("eval_duration") or 0) / 1e9
    return {"reply": content, "tokens": tokens, "prompt_tokens": int(top.get("prompt_eval_count") or 0),
            "tokens_per_second": round(tokens / eval_s, 1) if eval_s else 0.0,
            "load_seconds": round((top.get("load_duration") or 0) / 1e9, 2)}


def models_available() -> list[str]:
    """The allowed models Ollama has downloaded (empty if Ollama is not running)."""
    try:
        conn = http.client.HTTPConnection(HOST, PORT, timeout=5)
        try:
            conn.request("GET", "/api/tags")
            data = json.loads(conn.getresponse().read(MAX_REPLY))
        finally:
            conn.close()
    except Exception:  # noqa: BLE001
        return []
    names = {m.get("name") for m in data.get("models", [])}
    return [m for m in OLLAMA_MODELS if m in names]


def _log(kind: str, t, status: str, reason: str, label: str = "", bytes_out: int = 0):
    from privacy_gate.models import OutgoingLog

    lesson_id = getattr(t, "lesson_id", None)
    inputs = getattr(t, "inputs", ())
    fields = {}
    if label and isinstance(inputs, tuple):
        fields = {"inputs": {"label": label, "items": len(inputs), "chars": sum(len(x.value) for x in inputs)}}
    model = getattr(t, "model", "")
    return OutgoingLog.objects.create(
        service="ollama", kind=kind, lesson_id=lesson_id if type(lesson_id) is int else None, status=status,
        reason=reason[:200], fields=fields, bytes_out=bytes_out,
        model=model if type(model) is str and model in OLLAMA_MODELS else ("(not allowed)" if model else ""))


def _finish(row, status: str, reason: str, http_status: int | None = None, bytes_in: int = 0) -> None:
    row.status, row.reason, row.http_status, row.bytes_in = status, reason[:200], http_status, bytes_in
    row.save(update_fields=["status", "reason", "http_status", "bytes_in"])

