"""Local preview of the rendered sample deck: slide images with speaker notes.

Serves ./dev-data/phase1 on http://127.0.0.1:8765 only (never on the network).
The page reloads by itself when the deck is rebuilt.
Usage: .venv\\Scripts\\python scripts\\preview_server.py
"""

from __future__ import annotations

import html
import http.server
import json
import sys
from functools import partial
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from pptx import Presentation  # noqa: E402

SERVE_DIR = ROOT / "dev-data" / "phase1"
HOST, PORT = "127.0.0.1", 8765


def deck_path() -> Path | None:
    decks = sorted(SERVE_DIR.glob("*.pptx"), key=lambda p: p.stat().st_mtime)
    return decks[-1] if decks else None


def stamp() -> str:
    images = sorted((SERVE_DIR / "renders").glob("slide-*.png"))
    return str(max((p.stat().st_mtime for p in images), default=0))


def page() -> str:
    deck = deck_path()
    if deck is None:
        return "<p>No deck built yet. Run scripts/build_sample.py.</p>"
    prs = Presentation(str(deck))
    cards = []
    for i, slide in enumerate(prs.slides, 1):
        notes = slide.notes_slide.notes_text_frame.text if slide.has_notes_slide else ""
        cards.append(
            f'<section id="s{i}"><img src="renders/slide-{i:02d}.png?v={stamp()}" alt="Slide {i}" loading="lazy">'
            f'<div class="meta"><b>Slide {i}</b> · {html.escape(slide.slide_layout.name)}'
            f'<p>{html.escape(notes)}</p></div></section>'
        )
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>Sample deck preview</title>
<style>
 body {{ margin:0; font-family:"Segoe UI",system-ui,sans-serif; background:#E4E5E6; color:#1A1A1A; }}
 header {{ position:sticky; top:0; background:#A6192E; color:#fff; padding:12px 24px; display:flex; gap:24px; align-items:baseline; }}
 header a {{ color:#fff; }}
 main {{ max-width:1100px; margin:24px auto; padding:0 16px; display:grid; gap:28px; }}
 section {{ background:#fff; box-shadow:0 1px 3px rgba(0,0,0,.15); }}
 img {{ width:100%; display:block; border-bottom:1px solid #8C8E90; }}
 .meta {{ padding:12px 16px; font-size:15px; }} .meta p {{ margin:6px 0 0; color:#4A4B4D; }}
</style></head><body>
<header><b>{html.escape(deck.name)}</b><span>{len(prs.slides)} slides · rendered by PowerPoint</span>
<a href="{html.escape(deck.name)}" download>Download .pptx</a></header>
<main>{''.join(cards)}</main>
<script>
 let v = null;
 setInterval(async () => {{
   const r = await fetch('/stamp'); const s = await r.text();
   if (v === null) v = s; else if (s !== v) location.reload();
 }}, 2000);
</script></body></html>"""


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path in ("/", "/index.html"):
            self._send(page(), "text/html; charset=utf-8")
        elif self.path == "/stamp":
            self._send(stamp(), "text/plain")
        else:
            super().do_GET()

    def _send(self, body: str, ctype: str) -> None:
        data = body.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args) -> None:  # keep the console quiet
        pass


if __name__ == "__main__":
    handler = partial(Handler, directory=str(SERVE_DIR))
    with http.server.ThreadingHTTPServer((HOST, PORT), handler) as server:
        print(json.dumps({"preview": f"http://{HOST}:{PORT}/"}))
        server.serve_forever()
