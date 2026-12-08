"""Project data (References/, skill rules, logo) and image helpers for the Streamlit studio."""

import io
from pathlib import Path

import requests
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
REFS = ROOT / "References"
SKILL = ROOT / ".claude" / "skills" / "miraya-content-studio"
LOGO = ROOT / "Logo" / "miraya-logo-no-tagline.png"
IMG_EXT = {".png", ".jpg", ".jpeg", ".webp"}

# Higgsfield job settings, following .claude/skills/miraya-higgsfield-models/registry.md.
# Editable in the app (Advanced) because API endpoint ids can differ from the Higgsfield app's model names.
DEFAULT_JOBS = {
    "character_sheet": {
        "label": "Character sheet (16:9, 3 panels)",
        "endpoint": "bytedance/seedream/v4/edit",
        "params": {"resolution": "2K", "aspect_ratio": "16:9"},
    },
    "image_draft": {
        "label": "Image drafts (4:5, 1k)",
        "endpoint": "bytedance/seedream/v4/edit",
        "params": {"resolution": "1K", "width": 1080, "height": 1350},
    },
    "image_final": {
        "label": "Image finals (4:5, highest)",
        "endpoint": "bytedance/seedream/v4/edit",
        "params": {"resolution": "2K", "width": 1080, "height": 1350},
    },
}
REFS_FIELD = "image_urls"


def folders(kind: str) -> list[str]:
    base = REFS / kind
    if not base.exists():
        return []
    return sorted(p.name for p in base.iterdir() if p.is_dir() and not p.name.startswith((".", "_")))


def folder_images(kind: str, name: str) -> list[Path]:
    base = REFS / kind / name
    if not base.exists():
        return []
    return sorted(p for p in base.iterdir() if p.suffix.lower() in IMG_EXT)


def read_text(path: Path, limit: int = 12000) -> str:
    try:
        return path.read_text(encoding="utf-8")[:limit]
    except OSError:
        return ""


def folder_notes(kind: str, name: str) -> str:
    base = REFS / kind / name
    return "\n\n".join(read_text(p) for p in sorted(base.glob("*.md")) + sorted(base.glob("*.txt"))) if base.exists() else ""


def to_jpeg(data: bytes, max_side: int = 1600, quality: int = 88) -> bytes:
    img = Image.open(io.BytesIO(data))
    img = img.convert("RGB")
    img.thumbnail((max_side, max_side))
    out = io.BytesIO()
    img.save(out, "JPEG", quality=quality)
    return out.getvalue()


def download(url: str) -> bytes:
    r = requests.get(url, timeout=120)
    r.raise_for_status()
    return r.content


def size_of(data: bytes) -> tuple[int, int]:
    return Image.open(io.BytesIO(data)).size


def is_4x5(data: bytes) -> bool:
    w, h = size_of(data)
    return abs(w / h - 0.8) < 0.01


def stamp_logo(data: bytes, raise_steps: int = 0) -> tuple[bytes, dict]:
    """4:5 Instagram image: 1080x1350, logo 190 px wide, centred, bottom edge y=1270 (raised 40 px per step, cap 1100).
    Never crops: the image must already be 4:5."""
    img = Image.open(io.BytesIO(data)).convert("RGBA")
    if not is_4x5(data):
        raise ValueError(f"Image is {img.size[0]}x{img.size[1]}, not 4:5. Posted images are never cropped; regenerate at 4:5.")
    img = img.resize((1080, 1350), Image.LANCZOS)
    logo = Image.open(LOGO).convert("RGBA")
    w = 190
    h = round(logo.height * w / logo.width)
    logo = logo.resize((w, h), Image.LANCZOS)
    bottom = max(1100, 1270 - 40 * raise_steps)
    x, y = (1080 - w) // 2, bottom - h

    alpha = logo.getchannel("A").point(lambda a: int(a * 0.88))
    shadow = Image.new("RGBA", logo.size, (0, 0, 0, 0))
    shadow.putalpha(alpha.point(lambda a: int(a * 0.30)))
    shadow = shadow.filter(ImageFilter.GaussianBlur(5))
    img.alpha_composite(shadow, (x, y + 2))
    logo.putalpha(alpha)
    img.alpha_composite(logo, (x, y))

    out = io.BytesIO()
    img.convert("RGB").save(out, "JPEG", quality=95)
    return out.getvalue(), {"x": x, "y": y, "width": w, "height": h}


def rules_context(*names: str) -> str:
    """Brand + skill rules handed to Claude as its system prompt."""
    parts = [
        "You are the Miraya Content Studio art director. Miraya is a women's ethnic wear boutique "
        "(@miraya_india, Siliguri). Follow the rules below exactly. Never invent the outfit: it comes from the "
        "attached outfit photos. Never add a bindi unless the user asks. One output per job.",
        "## Colour palette\n" + read_text(REFS / "colorPallete.md"),
        "## Learnings from past scores\n" + read_text(ROOT / "Generations" / "_learnings.md", 6000),
        "## Performance insights\n" + read_text(ROOT / "Performance" / "insights.md", 6000),
    ]
    for n in ("brand.md",) + names:
        parts.append(f"## {n}\n" + read_text(SKILL / "references" / n, 20000))
    return "\n\n".join(p for p in parts if p.strip())
