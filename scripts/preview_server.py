"""Local preview of rendered decks: slide images with speaker notes.

Shows the sample deck (./dev-data/phase1) and every University Physics section deck (assets/up1/decks, renders in
dev-data/up1/renders) on http://127.0.0.1:8765 only (never on the network). A deck page reloads by itself when the
deck is rebuilt. Only files of known decks are served.
Usage: .venv\\Scripts\\python scripts\\preview_server.py
"""

from __future__ import annotations

import html
import http.server
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from pptx import Presentation  # noqa: E402

SAMPLE_DIR = ROOT / "dev-data" / "phase1"
UP1_DECKS = ROOT / "assets" / "up1" / "decks"
UP1_RENDERS = ROOT / "dev-data" / "up1" / "renders"
HOST, PORT = "127.0.0.1", 8765
SLIDE_PNG = re.compile(r"slide-\d{2}\.png")

STYLE = """
 body { margin:0; font-family:"Segoe UI",system-ui,sans-serif; background:#E4E5E6; color:#1A1A1A; }
 header { position:sticky; top:0; background:#A6192E; color:#fff; padding:12px 24px; display:flex; gap:24px;
          align-items:baseline; z-index:1; }
 header a { color:#fff; }
 main { max-width:1100px; margin:24px auto; padding:0 16px; display:grid; gap:28px; }
 section { background:#fff; }
 img { width:100%; display:block; border-bottom:1px solid #8C8E90; }
 .meta { padding:12px 16px; font-size:15px; } .meta p { margin:6px 0 0; color:#4A4B4D; white-space:pre-line; }
 h2 { margin:8px 0 4px; } ul { margin:0; padding-left:20px; line-height:1.8; } .list { background:#fff; padding:16px 24px; }
"""


def decks() -> dict[str, tuple[str, Path, Path]]:
    """Known decks: id -> (chapter label, .pptx file, folder of slide renders)."""
    found: dict[str, tuple[str, Path, Path]] = {}
    sample = sorted(SAMPLE_DIR.glob("*.pptx"), key=lambda p: p.stat().st_mtime)
    if sample:
        found["sample"] = ("Statics sample", sample[-1], SAMPLE_DIR / "renders")
    for pptx in sorted(UP1_DECKS.glob("*/*.pptx")):
        sid = pptx.name.split(" ", 1)[0]
        found[sid] = (pptx.parent.name, pptx, UP1_RENDERS / sid)
    return found


def stamp(renders: Path) -> str:
    return str(max((p.stat().st_mtime for p in renders.glob("slide-*.png")), default=0))


def shell(title: str, header: str, body: str, script: str = "") -> str:
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
            f"<style>{STYLE}</style></head><body><header>{header}</header><main>{body}</main>{script}</body></html>")


def index() -> str:
    groups: dict[str, list[str]] = {}
    for sid, (chapter, pptx, _) in decks().items():
        groups.setdefault(chapter, []).append(f'<li><a href="/deck/{sid}">{html.escape(pptx.stem)}</a></li>')
    body = "".join(f'<div class="list"><h2>{html.escape(ch)}</h2><ul>{"".join(items)}</ul></div>'
                   for ch, items in groups.items())
    return shell("Deck previews", "<b>Deck previews</b><span>rendered by PowerPoint</span>", body or "<p>No decks.</p>")


def deck_page(sid: str) -> str | None:
    known = decks().get(sid)
    if known is None:
        return None
    _, pptx, renders = known
    prs = Presentation(str(pptx))
    v = stamp(renders)
    cards = []
    for i, slide in enumerate(prs.slides, 1):
        notes = slide.notes_slide.notes_text_frame.text if slide.has_notes_slide else ""
        cards.append(f'<section id="s{i}"><img src="/img/{sid}/slide-{i:02d}.png?v={v}" alt="Slide {i}" '
                     f'loading="lazy"><div class="meta"><b>Slide {i}</b> · {html.escape(slide.slide_layout.name)}'
                     f"<p>{html.escape(notes)}</p></div></section>")
    header = (f'<a href="/">All decks</a><b>{html.escape(pptx.stem)}</b><span>{len(prs.slides)} slides</span>'
              f'<a href="/pptx/{sid}">Download .pptx</a>')
    script = f"""<script>
 let v = null;
 setInterval(async () => {{
   const s = await (await fetch('/stamp/{sid}')).text();
   if (v === null) v = s; else if (s !== v) location.reload();
 }}, 2000);
</script>"""
    return shell(pptx.stem, header, "".join(cards), script)


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        path = unquote(self.path.split("?", 1)[0])
        parts = [p for p in path.split("/") if p]
        known = decks()
        if not parts or parts == ["index.html"]:
            self._send(index().encode("utf-8"), "text/html; charset=utf-8")
        elif len(parts) == 2 and parts[0] == "deck" and (body := deck_page(parts[1])) is not None:
            self._send(body.encode("utf-8"), "text/html; charset=utf-8")
        elif len(parts) == 2 and parts[0] == "stamp" and parts[1] in known:
            self._send(stamp(known[parts[1]][2]).encode(), "text/plain")
        elif len(parts) == 3 and parts[0] == "img" and parts[1] in known and SLIDE_PNG.fullmatch(parts[2]):
            img = known[parts[1]][2] / parts[2]
            self._send(img.read_bytes(), "image/png") if img.is_file() else self.send_error(404)
        elif len(parts) == 2 and parts[0] == "pptx" and parts[1] in known:
            pptx = known[parts[1]][1]
            self._send(pptx.read_bytes(), "application/vnd.openxmlformats-officedocument.presentationml.presentation",
                       f'attachment; filename="{pptx.name}"')
        else:
            self.send_error(404)

    def _send(self, data: bytes, ctype: str, disposition: str | None = None) -> None:
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        if disposition:
            self.send_header("Content-Disposition", disposition.encode("latin-1", "replace").decode("latin-1"))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args) -> None:  # keep the console quiet
        pass


if __name__ == "__main__":
    with http.server.ThreadingHTTPServer((HOST, PORT), Handler) as server:
        print(json.dumps({"preview": f"http://{HOST}:{PORT}/"}))
        server.serve_forever()
