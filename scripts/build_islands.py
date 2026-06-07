#!/usr/bin/env python3
"""Build marimo island HTML artifacts for SNN interactive demos.

Outputs one HTML file per notebook into site/public/islands/{app_id}.html.
Uses MarimoIslandGenerator when marimo is installed; otherwise generates
placeholder HTML with static matplotlib SVG plots.
"""

from __future__ import annotations

import asyncio
import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTEBOOKS_DIR = ROOT / "notebooks"
OUTPUT_DIR = ROOT / "site" / "public" / "islands"


def extract_app_id(notebook_path: Path) -> str:
    text = notebook_path.read_text(encoding="utf-8")
    match = re.search(r'^APP_ID\s*=\s*["\']([^"\']+)["\']', text, re.MULTILINE)
    if match:
        return match.group(1)
    return notebook_path.stem.replace("_", "-")


def list_notebooks() -> list[Path]:
    return sorted(NOTEBOOKS_DIR.glob("*.py"))


def build_with_marimo(notebook_path: Path, app_id: str, output_path: Path) -> bool:
    try:
        from marimo import MarimoIslandGenerator
    except ImportError:
        return False

    async def _build() -> str:
        generator = MarimoIslandGenerator.from_file(str(notebook_path), display_code=False)
        await generator.build()
        head = generator.render_head()
        body = generator.render_body() if hasattr(generator, "render_body") else ""
        if not body and hasattr(generator, "render_html"):
            return generator.render_html(include_code=False)
        return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{app_id}</title>
  {head}
</head>
<body>
  <div class="marimo-island" data-app-id="{app_id}">
    {body}
  </div>
</body>
</html>"""

    html = asyncio.run(_build())
    output_path.write_text(html, encoding="utf-8")
    return True


def _render_placeholder_svg(app_id: str, title: str) -> str:
    """Generate a simple SVG placeholder plot."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 200" width="100%" height="auto">
  <rect width="400" height="200" fill="#f8fafc"/>
  <text x="200" y="30" text-anchor="middle" font-family="system-ui,sans-serif" font-size="14" fill="#334155">{title}</text>
  <polyline points="40,160 100,120 160,140 220,80 280,100 340,60 360,70"
    fill="none" stroke="#2563eb" stroke-width="2"/>
  <text x="200" y="185" text-anchor="middle" font-family="system-ui,sans-serif" font-size="11" fill="#64748b">
    Static preview — install marimo for interactive islands
  </text>
</svg>"""


def build_placeholder(notebook_path: Path, app_id: str, output_path: Path) -> None:
    title = app_id.replace("-", " ").title()
    svg = _render_placeholder_svg(app_id, title)

    # Also save standalone SVG alongside HTML
    svg_path = output_path.with_suffix(".svg")
    svg_path.write_text(svg, encoding="utf-8")

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{title} — placeholder</title>
  <style>
    body {{ font-family: system-ui, sans-serif; max-width: 720px; margin: 2rem auto; padding: 0 1rem; color: #334155; }}
    .notice {{ background: #fef3c7; border: 1px solid #f59e0b; border-radius: 6px; padding: 0.75rem 1rem; margin-bottom: 1rem; font-size: 0.9rem; }}
    .island {{ border: 1px solid #e2e8f0; border-radius: 8px; padding: 1rem; background: #fff; }}
  </style>
</head>
<body>
  <div class="marimo-island" data-app-id="{app_id}">
    <div class="notice">
      Marimo is not installed. Showing static placeholder for <code>{notebook_path.name}</code>.
      Run <code>pip install marimo</code> and rebuild for interactive islands.
    </div>
    <div class="island">
      {svg}
    </div>
  </div>
</body>
</html>"""
    output_path.write_text(html, encoding="utf-8")


def build_all() -> list[Path]:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    created: list[Path] = []

    notebooks = list_notebooks()
    if not notebooks:
        print(f"No notebooks found in {NOTEBOOKS_DIR}", file=sys.stderr)
        return created

    marimo_available = importlib.util.find_spec("marimo") is not None
    mode = "marimo" if marimo_available else "placeholder"
    print(f"Building {len(notebooks)} islands ({mode} mode) → {OUTPUT_DIR}")

    for nb in notebooks:
        app_id = extract_app_id(nb)
        out = OUTPUT_DIR / f"{app_id}.html"
        if marimo_available:
            try:
                ok = build_with_marimo(nb, app_id, out)
            except Exception as exc:
                print(f"  WARN {nb.name}: marimo build failed ({exc}), using placeholder", file=sys.stderr)
                ok = False
            if not ok:
                build_placeholder(nb, app_id, out)
        else:
            build_placeholder(nb, app_id, out)
        created.append(out)
        print(f"  ✓ {app_id}.html")

    return created


def main() -> int:
    created = build_all()
    print(f"\nDone — {len(created)} island(s) written.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
