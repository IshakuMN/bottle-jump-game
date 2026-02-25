import base64
import mimetypes
import re
import urllib.request
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
SOURCE_HTML = PROJECT_ROOT / "index.html"
OUTPUT_HTML = PROJECT_ROOT / "index_single_file.html"


def to_data_url(file_path: Path) -> str:
    mime, _ = mimetypes.guess_type(file_path.as_posix())
    if not mime:
        mime = "application/octet-stream"
    payload = base64.b64encode(file_path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{payload}"


def inline_external_scripts(html: str) -> str:
    pattern = re.compile(r'<script\s+src="(https?://[^"]+)"\s*></script>')

    def repl(match):
        url = match.group(1)
        try:
            with urllib.request.urlopen(url) as response:
                content = response.read().decode("utf-8")
            return f"<script>\n{content}\n</script>"
        except Exception as error:
            print(f"[warn] Failed to inline script: {url} ({error})")
            return match.group(0)

    return pattern.sub(repl, html)


def build_single_file() -> None:
    html = SOURCE_HTML.read_text(encoding="utf-8")

    asset_paths = [
        "bottle_assets/BG_seg.png",
        "bottle_assets/shelf.png",
        "bottle_assets/ball.png",
        "bottle_assets/chair.png",
        "bottle_assets/download.png",
        "bottle_assets/imposter/imposter.png",
        "bottle_assets/dust/dust.png",
        "bottle_assets/imposter/imposter.json",
        "bottle_assets/dust/dust.json",
        "bottle_assets/audio/bg.mp3",
        "bottle_assets/audio/jump.mp3",
    ]

    for rel_path in asset_paths:
        abs_path = PROJECT_ROOT / rel_path
        data_url = to_data_url(abs_path)
        html = html.replace(f'"{rel_path}"', f'"{data_url}"')
        html = html.replace(f"'{rel_path}'", f"'{data_url}'")

    html = inline_external_scripts(html)

    OUTPUT_HTML.write_text(html, encoding="utf-8")
    size_mb = OUTPUT_HTML.stat().st_size / (1024 * 1024)
    print(f"done: {OUTPUT_HTML.name} ({size_mb:.2f} MB)")


def build_zip() -> None:
    """Build the single-file HTML and package it as index.html inside build_html.zip."""
    import zipfile

    build_single_file()
    zip_path = PROJECT_ROOT / "build_html.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(OUTPUT_HTML, arcname="index.html")
    size_kb = zip_path.stat().st_size / 1024
    print(f"zip:  {zip_path.name} ({size_kb:.0f} KB) → contains index.html")


if __name__ == "__main__":
    build_zip()
