#!/usr/bin/env python3
"""Miraya Content Studio helper.

Run from anywhere inside the Miraya<>Higgsfield project (or set MIRAYA_ROOT).
Python 3 stdlib + a native macOS helper (scripts/media.swift, auto-compiled with swiftc on first use).
No ffmpeg / Pillow needed.

Commands:
  scan                                   inventory References/ and flag gaps
  new-shoot <model> <outfit> <location>  create Sample Generation + Instagram Ready Shots folders
  pull <shoot> <sheet|image|final-image> <url...>
                                         download Higgsfield image results into Sample Generation (drafts / finals)
  add-video <shoot> <file...>            copy a video the user generated into Sample Generation/VideoGenerations
                                         as reel-NN (videos are never generated or pulled by Claude)
  pull-model <Name> <url...>             download new-model sheet candidates into References/Models/<Name>/_candidates
  pick-model <Name> <file...>            move the picked candidate(s) into References/Models/<Name>/
  promote <shoot> [--raise N] [--no-logo] <file...>
                                         copy approved files to Instagram Ready Shots, scaled to 1080x1350 / 1080x1920
                                         (refuses files that are not already 4:5 / 9:16; never crops), stamp the logo
  relogo <shoot> <ready-file> --raise N  re-stamp a promoted 4:5 image from its clean source, logo moved up N x 40px
  logo <in> <out> [--raise N]            stamp the logo on a 9:16 / 4:5 file; <out> must be inside Instagram Ready Shots
  check <path>                           report size and aspect ratio of media under a path
  scores                                 aggregate every generationScore.md
  frames <video> [out_dir] [fps]         extract frames (default 1 fps) for reviewing a reel / reference video
"""
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
TEMPLATES = SKILL_DIR / "templates"
IMG_EXT = {".png", ".jpg", ".jpeg", ".webp", ".heic", ".tif", ".tiff"}
VID_EXT = {".mp4", ".mov", ".m4v", ".webm"}
IMG_SIZE = (1080, 1350)   # 4:5
VID_SIZE = (1080, 1920)   # 9:16
TEMPLATE_SHOOT = re.compile(r"^Name in Outfi[tr] \(Location\d*\)$")
AXES = [
    "Character consistency",
    "Camera Movement",
    "Outfit and Embroidery/ Design Consistency",
    "Font Color Pallete",
    "Lighting",
    "Character Movement",
]


# ---------------------------------------------------------------- helpers
def die(msg):
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def project_root():
    env = os.environ.get("MIRAYA_ROOT")
    if env:
        return Path(env).expanduser().resolve()
    for p in [Path.cwd(), *Path.cwd().parents, *SKILL_DIR.parents]:
        if (p / "References").is_dir() and (p / "Generations").is_dir():
            return p
    default = Path.home() / "Desktop" / "Miraya<>Higgsfield"
    if default.is_dir():
        return default
    die("Project root not found (needs References/ and Generations/). Set MIRAYA_ROOT.")


def media_files(folder):
    if not folder.is_dir():
        return []
    return sorted(f for f in folder.rglob("*")
                  if f.is_file() and f.suffix.lower() in IMG_EXT | VID_EXT | {".md", ".txt", ".ttf", ".otf", ".woff", ".woff2", ".svg", ".pdf"}
                  and not f.name.startswith(".") and "_candidates" not in f.parts)


def shoot_dirs(root, shoot):
    gen = root / "Generations"
    return gen / "Sample Generation" / shoot, gen / "Instagram Ready Shots" / shoot


def is_template(name):
    return bool(TEMPLATE_SHOOT.match(name))


def next_index(folder, prefix):
    pat = re.compile(re.escape(prefix) + r"(\d+)")
    nums = [int(m.group(1)) for f in folder.glob("*") if (m := pat.search(f.stem))]
    return max(nums, default=0) + 1


def fill(text, **kw):
    for k, v in kw.items():
        text = text.replace("{" + k + "}", v)
    return text


def copy_template(name, dest, **kw):
    if dest.exists() and dest.stat().st_size > 0:
        return False
    dest.write_text(fill((TEMPLATES / name).read_text(), **kw))
    return True


MEDIA_SRC = SKILL_DIR / "scripts" / "media.swift"
MEDIA_BIN = SKILL_DIR / "scripts" / ".bin" / "miraya-media"


def media_bin():
    if not MEDIA_BIN.exists() or MEDIA_BIN.stat().st_mtime < MEDIA_SRC.stat().st_mtime:
        if not shutil.which("swiftc"):
            die("swiftc not found. Install Xcode Command Line Tools: xcode-select --install")
        MEDIA_BIN.parent.mkdir(exist_ok=True)
        print("compiling media helper (one time)...")
        r = subprocess.run(["swiftc", "-O", str(MEDIA_SRC), "-o", str(MEDIA_BIN)], capture_output=True, text=True)
        if r.returncode != 0:
            die("swiftc failed:\n" + r.stderr[-2000:])
    return str(MEDIA_BIN)


def media(*args):
    r = subprocess.run([media_bin(), *map(str, args)], capture_output=True, text=True)
    if r.returncode != 0:
        die(r.stderr.strip() or "media helper failed")
    return r.stdout


def probe(path):
    try:
        d = json.loads(media("probe", path))
        return int(d["width"]), int(d["height"]), float(d["duration"])
    except (ValueError, KeyError, SystemExit):
        return None


def image_size(path):
    p = probe(path)
    return p[:2] if p else None


def video_size(path):
    return probe(path)


# ---------------------------------------------------------------- logo (spec: references/logo-spec.md)
LOGO_SRC_NAME = "Studio-Project_optimized_500.png"
LOGO_CLEAN_NAME = "miraya-logo-no-tagline.png"   # generated: gold peacock + wordmark, tagline removed, trimmed


def logo_path(root):
    src = root / "Logo" / LOGO_SRC_NAME
    if not src.exists():
        cands = [f for f in (root / "Logo").glob("*.png") if f.name != LOGO_CLEAN_NAME]
        if not cands:
            die("No logo PNG in Logo/")
        src = cands[0]
    clean = root / "Logo" / LOGO_CLEAN_NAME
    if not clean.exists() or clean.stat().st_mtime < src.stat().st_mtime:
        print(media("prep-logo", src, clean).strip())
    return clean


def logo_geometry(kind, W, H, logo_aspect, raise_steps=0):
    """Return (lw, cx, bottom, checks) in px for a W x H frame. kind = 'video' (9:16) or 'image' (4:5)."""
    sx, checks = W / 1080, []
    if kind == "video":
        sy = H / 1920
        lw, cx, bottom = 200 * sx, W / 2, 1460 * sy
        lh = lw / logo_aspect
        x0, x1, top = cx - lw / 2, cx + lw / 2, bottom - lh
        checks = [
            ("centred x=540", abs(cx - W / 2) < 1),
            ("bottom edge y=1460 (+-10)", abs(bottom - 1460 * sy) <= 10 * sy),
            ("width 180-220", 180 * sx <= lw <= 220 * sx),
            ("clear of bottom 440px (>=20px gap)", bottom <= (1920 - 440 - 20) * sy),
            ("clear of right 150px", x1 <= (1080 - 150) * sx),
            ("clear of top 220px", top >= 220 * sy),
            ("tagline removed", True),
        ]
    else:
        sy = H / 1350
        lw, cx = 190 * sx, W / 2
        bottom = max(1270 - 40 * raise_steps, 1100) * sy
        if 1270 - 40 * raise_steps < 1100:
            print("  NOTE: raise capped at bottom edge y=1100 (spec limit).")
        lh = lw / logo_aspect
        x0, x1, top = cx - lw / 2, cx + lw / 2, bottom - lh
        checks = [
            ("centred x=540", abs(cx - W / 2) < 1),
            ("bottom edge y=1270 (+-10)" if raise_steps == 0 else f"bottom edge raised {raise_steps}x40px, >= y=1100",
             abs(bottom - 1270 * sy) <= 10 * sy if raise_steps == 0 else bottom >= 1100 * sy - 1),
            ("width 170-210", 170 * sx <= lw <= 210 * sx),
            ("clear of bottom 60px", bottom <= (1350 - 60) * sy),
            ("clear of bottom-left 120x120", not (x0 < 120 * sx and bottom > (1350 - 120) * sy)),
            ("clear of top-right 160x100", not (x1 > (1080 - 160) * sx and top < 100 * sy)),
            ("clear of left/right 40px", x0 >= 40 * sx and x1 <= (1080 - 40) * sx),
            ("tagline removed", True),
        ]
    return lw, cx, bottom, checks


def stamp(kind, src, out, root, size, raise_steps=0, with_logo=True):
    """Cover-crop src to size and (optionally) stamp the logo. Prints the spec report."""
    tw, th = size
    args = [kind, src, out, tw, th]
    if with_logo:
        lp = logo_path(root)
        lwpx, lhpx = image_size(lp)
        lw, cx, bottom, checks = logo_geometry(kind, tw, th, lwpx / lhpx, raise_steps)
        args += [lp, f"{lw:.2f}", f"{cx:.2f}", f"{bottom:.2f}"]
    res = media(*args)
    for line in res.splitlines():
        if line.startswith("LOGO"):
            print("  " + line)
    if with_logo:
        failed = [n for n, ok in checks if not ok]
        print("  checks: " + ", ".join(f"{n} {'OK' if ok else 'FAIL'}" for n, ok in checks))
        if failed:
            die("logo spec check failed: " + "; ".join(failed))
        if kind == "image":
            print("  CHECK 6 (visual): open the image; if the logo covers embroidery / neckline / hem, run relogo with --raise 1, 2, ...")


def ratio_name(w, h):
    r = w / h
    for name, val in [("9:16", 9 / 16), ("4:5", 4 / 5), ("3:4", 3 / 4), ("2:3", 2 / 3), ("1:1", 1.0),
                      ("16:9", 16 / 9), ("4:3", 4 / 3), ("3:2", 3 / 2)]:
        if abs(r - val) < 0.01:
            return name
    return f"{r:.3f}"


# ---------------------------------------------------------------- commands
def cmd_scan(_args):
    root = project_root()
    ref = root / "References"
    print(f"Project: {root}\n")
    gaps = []
    for section in ["Models", "Outfits", "Locations", "Pose reference for still shots", "VideoReference"]:
        base = ref / section
        print(f"## {section}")
        subs = sorted(p for p in base.iterdir() if p.is_dir()) if base.is_dir() else []
        if not subs:
            print("  (no subfolders)")
            gaps.append(f"{section}: no subfolders")
        for s in subs:
            files = media_files(s)
            imgs = sum(f.suffix.lower() in IMG_EXT for f in files)
            vids = sum(f.suffix.lower() in VID_EXT for f in files)
            notes = [f.name for f in files if f.suffix.lower() in {".md", ".txt"}]
            flag = "" if files else "   <-- EMPTY"
            extra = f", notes: {', '.join(notes)}" if notes else ""
            print(f"  - {s.name}: {imgs} images, {vids} videos{extra}{flag}")
            if not files:
                gaps.append(f"{section}/{s.name} is empty")
        print()
    pal = ref / "colorPallete.md"
    pal_ok = pal.exists() and pal.read_text().strip()
    print(f"## colorPallete.md: {'filled - single source for every colour decision' if pal_ok else 'EMPTY -> ask the user to fill it (starter palette in references/brand.md)'}")
    if not pal_ok:
        gaps.append("References/colorPallete.md is empty")
    for lang in ["English", "Hindi"]:
        fonts = [f.name for f in media_files(ref / "Fonts" / lang) if f.suffix.lower() in {".ttf", ".otf", ".woff", ".woff2"}]
        print(f"## Fonts/{lang}: {', '.join(fonts) if fonts else 'EMPTY -> Google Fonts stand-ins'}")
        if not fonts:
            gaps.append(f"Fonts/{lang} empty")
    logos = media_files(root / "Logo")
    print(f"## Logo: {', '.join(f.name for f in logos) if logos else 'EMPTY'}  (auto-stamped bottom centre on every promoted reel + image)")
    if not logos:
        gaps.append("Logo folder empty - promote will fail until the logo PNG is added")
    learn = root / "Generations" / "_learnings.md"
    print(f"## Generations/_learnings.md: {'present' if learn.exists() else 'missing (created on first new-shoot)'}")
    existing = [p.name for p in (root / "Generations" / "Sample Generation").glob("*") if p.is_dir() and not is_template(p.name)]
    print(f"## Existing shoots: {', '.join(existing) if existing else 'none'}")
    if gaps:
        print("\nGAPS:\n  - " + "\n  - ".join(gaps))
        print("Model + outfit photos are required for a shoot. Everything else has defaults.")


def cmd_new_shoot(args):
    if len(args) != 3:
        die('usage: new-shoot "<Model>" "<Outfit>" "<Location>"')
    model, outfit, location = args
    root = project_root()
    ref = root / "References"
    for section, name in [("Models", model), ("Outfits", outfit), ("Locations", location)]:
        if not (ref / section / name).is_dir():
            print(f"WARNING: References/{section}/{name} does not exist (check spelling).")
    shoot = f"{model} in {outfit} ({location})"
    sample, ready = shoot_dirs(root, shoot)
    for d in [sample / "CharacterSheet", sample / "ImageGenerations", sample / "VideoGenerations",
              ready / "ImageGenerations", ready / "VideoGenerations"]:
        d.mkdir(parents=True, exist_ok=True)
    today = datetime.date.today().isoformat()
    kw = dict(SHOOT=shoot, DATE=today, MODEL=model, OUTFIT=outfit, LOCATION=location, MODELS="<fill>")
    copy_template("prompts.md", sample / "prompts.md", **kw)
    copy_template("caption.md", ready / "caption.md", **kw)
    copy_template("generationScore.md", ready / "generationScore.md", **kw)
    copy_template("_learnings.md", root / "Generations" / "_learnings.md", **kw)
    print(f"Shoot ready: {shoot}\n  {sample}\n  {ready}")


def cmd_pull(args):
    if len(args) < 3:
        die('usage: pull "<Shoot>" <sheet|image|final-image> <url> [<url> ...]')
    shoot, kind, urls = args[0], args[1], args[2:]
    root = project_root()
    sample, _ = shoot_dirs(root, shoot)
    sub = {"image": ("ImageGenerations", "img-"), "sheet": ("CharacterSheet", "sheet-"),
           "final-image": ("ImageGenerations", "final-img-")}.get(kind)
    if not sub:
        die("kind must be sheet, image or final-image (videos: the user generates them; use add-video)")
    dest = sample / sub[0]
    if not dest.is_dir():
        die(f"{dest} missing; run new-shoot first")
    for url in urls:
        if not url.startswith("https://"):
            print(f"skip (not https): {url}")
            continue
        ext = Path(urllib.parse.urlparse(url).path).suffix.lower() or ".png"
        n = next_index(dest, f" - {sub[1]}")
        out = dest / f"{shoot} - {sub[1]}{n:02d}{ext}"
        req = urllib.request.Request(url, headers={"User-Agent": "miraya-content-studio/1.0"})
        with urllib.request.urlopen(req, timeout=300) as r, open(out, "wb") as f:
            shutil.copyfileobj(r, f)
        src_id = re.search(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", url)
        print(f"saved {out.name}  ({out.stat().st_size // 1024} KB){'  id ' + src_id.group(0) if src_id else ''}")


def cmd_add_video(args):
    """Copy videos the user generated themselves into Sample Generation/<Shoot>/VideoGenerations as reel-NN."""
    if len(args) < 2:
        die('usage: add-video "<Shoot>" <video file> [<video file> ...]')
    shoot, files = args[0], [Path(a).expanduser() for a in args[1:]]
    sample, _ = shoot_dirs(project_root(), shoot)
    dest = sample / "VideoGenerations"
    if not dest.is_dir():
        die(f"{dest} missing; run new-shoot first")
    for f in files:
        if not f.is_file():
            die(f"not found: {f}")
        if f.suffix.lower() not in VID_EXT:
            die(f"not a video: {f.name}")
        n = next_index(dest, " - reel-")
        out = dest / f"{shoot} - reel-{n:02d}{f.suffix.lower()}"
        shutil.copy2(f, out)
        print(f"added {out.name}  ({out.stat().st_size // 1024} KB); next: promote it for the logo")


def cmd_pull_model(args):
    """Download new-model sheet candidates into References/Models/<Name>/_candidates/."""
    if len(args) < 2:
        die('usage: pull-model <Name> <url> [<url> ...]')
    name, urls = args[0], args[1:]
    dest = project_root() / "References" / "Models" / name / "_candidates"
    dest.mkdir(parents=True, exist_ok=True)
    for url in urls:
        if not url.startswith("https://"):
            print(f"skip (not https): {url}")
            continue
        ext = Path(urllib.parse.urlparse(url).path).suffix.lower() or ".png"
        n = next_index(dest, " - model-sheet-")
        out = dest / f"{name} - model-sheet-{n:02d}{ext}"
        req = urllib.request.Request(url, headers={"User-Agent": "miraya-content-studio/1.0"})
        with urllib.request.urlopen(req, timeout=300) as r, open(out, "wb") as f:
            shutil.copyfileobj(r, f)
        info = probe(out)
        size = f"  {info[0]}x{info[1]} ({ratio_name(info[0], info[1])})" if info else ""
        print(f"saved _candidates/{out.name}{size}")


def cmd_pick_model(args):
    """Move the picked candidate(s) from _candidates/ into References/Models/<Name>/."""
    if len(args) < 2:
        die('usage: pick-model <Name> <candidate file> [...]')
    folder = project_root() / "References" / "Models" / args[0]
    for f in args[1:]:
        src = Path(f) if Path(f).is_file() else folder / "_candidates" / Path(f).name
        if not src.is_file():
            die(f"not found: {f}")
        dst = folder / src.name
        shutil.move(str(src), str(dst))
        print(f"picked {dst.relative_to(project_root())}")


def require_ratio(src, w, h, target):
    """Posted assets are never cropped: the file must already be 4:5 (images) or 9:16 (reels)."""
    if abs(w / h - target[0] / target[1]) > 0.005:
        die(f"{Path(src).name} is {w}x{h} ({ratio_name(w, h)}), not {ratio_name(*target)}. "
            "Posted assets are never cropped or outpainted: regenerate it at the right ratio "
            "(see miraya-higgsfield-models/registry.md).")


def load_sources(folder):
    f = folder / ".sources.json"
    return json.loads(f.read_text()) if f.exists() else {}


def save_sources(folder, data):
    (folder / ".sources.json").write_text(json.dumps(data, indent=2))


def pop_flag(args, flag, has_value=False):
    if flag not in args:
        return None if has_value else False
    i = args.index(flag)
    if has_value:
        val = args[i + 1]
        del args[i:i + 2]
        return val
    del args[i]
    return True


def cmd_promote(args):
    args = list(args)
    raise_steps = int(pop_flag(args, "--raise", True) or 0)
    no_logo = pop_flag(args, "--no-logo")
    if len(args) < 2:
        die('usage: promote "<Shoot>" [--raise N] [--no-logo] <file> [<file> ...]  (files in carousel / reel order)')
    shoot, files = args[0], [Path(a).expanduser() for a in args[1:]]
    root = project_root()
    sample, ready = shoot_dirs(root, shoot)
    for f in files:
        if not f.is_absolute() and not f.exists():
            for cand in [sample / f, sample / "ImageGenerations" / f, sample / "VideoGenerations" / f]:
                if cand.exists():
                    f = cand
                    break
        if not f.exists():
            die(f"not found: {f}")
        if "CharacterSheet" in f.parts or " - sheet-" in f.name:
            die(f"{f.name} is a character sheet. Character sheets never get the logo and never go to Instagram Ready Shots.")
        ext = f.suffix.lower()
        if ext in IMG_EXT:
            dest, kind, size = ready / "ImageGenerations", "image", IMG_SIZE
            n = next_index(dest, f"{shoot} - ")
            out = dest / f"{shoot} - {n:02d}{'.jpg' if ext in ('.jpg', '.jpeg') else '.png'}"
        elif ext in VID_EXT:
            dest, kind, size = ready / "VideoGenerations", "video", VID_SIZE
            n = next_index(dest, "reel-")
            out = dest / f"{shoot} - reel-{n:02d}.mp4"
        else:
            die(f"unsupported file: {f}")
        p = probe(f) or die(f"cannot read {f}")
        require_ratio(f, p[0], p[1], size)
        stamp(kind, f, out, root, size, raise_steps, not no_logo)
        src = load_sources(dest)
        src[out.name] = {"source": str(f), "raise": raise_steps, "logo": not no_logo}
        save_sources(dest, src)
        print(f"promoted -> {out.relative_to(root)}")


def cmd_relogo(args):
    args = list(args)
    raise_steps = int(pop_flag(args, "--raise", True) or 0)
    if len(args) != 2:
        die('usage: relogo "<Shoot>" "<ready file name>" --raise N')
    shoot, name = args
    root = project_root()
    _, ready = shoot_dirs(root, shoot)
    dest = ready / "ImageGenerations"
    src = load_sources(dest)
    if name not in src:
        die(f"{name} has no recorded source in {dest}/.sources.json")
    stamp("image", src[name]["source"], dest / name, root, IMG_SIZE, raise_steps, True)
    src[name]["raise"] = raise_steps
    save_sources(dest, src)
    print(f"re-stamped {name} (raise {raise_steps} x 40px)")


def cmd_logo(args):
    args = list(args)
    raise_steps = int(pop_flag(args, "--raise", True) or 0)
    if len(args) != 2:
        die("usage: logo <in> <out> [--raise N]")
    src, out = Path(args[0]).expanduser(), Path(args[1]).expanduser()
    if "CharacterSheet" in src.parts or " - sheet-" in src.name:
        die("Character sheets never get the logo.")
    if "Instagram Ready Shots" not in out.resolve().parts:
        die("The logo is only ever added to files in Generations/Instagram Ready Shots. Use promote for shoot assets.")
    p = probe(src) or die(f"cannot read {src}")
    kind = "video" if src.suffix.lower() in VID_EXT else "image"
    if kind == "video" and out.suffix.lower() != ".mp4":
        out = out.with_suffix(".mp4")
    size = VID_SIZE if kind == "video" else IMG_SIZE
    require_ratio(src, p[0], p[1], size)
    stamp(kind, src, out, project_root(), size, raise_steps, True)
    print(f"wrote {out}")


def cmd_check(args):
    root = project_root()
    target = Path(args[0]).expanduser() if args else root / "Generations" / "Instagram Ready Shots"
    files = [target] if target.is_file() else sorted(p for p in target.rglob("*") if p.suffix.lower() in IMG_EXT | VID_EXT)
    bad = 0
    for f in files:
        if f.suffix.lower() in IMG_EXT:
            s = image_size(f)
            want, kind = IMG_SIZE, "image"
        else:
            v = video_size(f)
            s = v[:2] if v else None
            want, kind = VID_SIZE, "video"
        if not s:
            print(f"?    {f}  (cannot read)")
            continue
        ok = tuple(s) == want if "Instagram Ready Shots" in str(f) else ratio_name(*s) in ("4:5", "9:16")
        bad += not ok
        print(f"{'OK ' if ok else 'BAD'}  {s[0]}x{s[1]} {ratio_name(*s):>6}  {kind}  {f.relative_to(root) if root in f.parents else f}")
    print(f"\n{len(files)} files, {bad} not at target ({IMG_SIZE[0]}x{IMG_SIZE[1]} images / {VID_SIZE[0]}x{VID_SIZE[1]} reels).")


def parse_score(cell):
    m = re.search(r"\b([1-5](?:\.\d)?)\b", cell or "")
    return float(m.group(1)) if m else None


def cmd_scores(_args):
    root = project_root()
    files = sorted((root / "Generations" / "Instagram Ready Shots").glob("*/generationScore.md"))
    files = [f for f in files if not is_template(f.parent.name)]
    if not files:
        print("No shoot score files yet.")
        return
    totals = {a: {"user": [], "claude": []} for a in AXES}
    for f in files:
        text = f.read_text()
        print(f"## {f.parent.name}")
        rated = False
        for line in text.splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 4 and cells[0] in AXES:
                claude, user = parse_score(cells[1]), parse_score(cells[3])
                note = cells[4] if len(cells) > 4 else ""
                if claude is not None:
                    totals[cells[0]]["claude"].append(claude)
                if user is not None:
                    totals[cells[0]]["user"].append(user)
                    rated = True
                if user is not None or note:
                    print(f"  {cells[0]}: you {user if user is not None else '-'} | claude {claude if claude is not None else '-'}  {note}")
        free = re.findall(r"## What could be done better \(You\)\n(.*?)(?=\n## |\Z)", text, re.S)
        free = free[0].strip() if free else ""
        if free and free != "-":
            print(f"  Your notes: {free}")
        if not rated:
            print("  (not rated by you yet)")
    print("\n## Averages (user score wins; claude self-score shown for reference)")
    for a in AXES:
        u, c = totals[a]["user"], totals[a]["claude"]
        ua = f"{sum(u) / len(u):.1f} (n={len(u)})" if u else "-"
        ca = f"{sum(c) / len(c):.1f}" if c else "-"
        weak = "  <-- WEAK, add countermeasure" if u and sum(u) / len(u) < 3.5 else ""
        print(f"  {a:45s} you {ua:12s} claude {ca}{weak}")


def cmd_frames(args):
    if not args:
        die("usage: frames <video> [out_dir] [fps]")
    src = Path(args[0]).expanduser()
    out = Path(args[1]).expanduser() if len(args) > 1 else Path(os.environ.get("TMPDIR", "/tmp")) / f"miraya-frames-{src.stem}"
    fps = args[2] if len(args) > 2 else "1"
    info = probe(src)
    if info:
        print(f"{src.name}: {info[0]}x{info[1]} ({ratio_name(info[0], info[1])}), {info[2]:.1f}s")
    print(media("frames", src, out, fps).strip())


COMMANDS = {"scan": cmd_scan, "new-shoot": cmd_new_shoot, "pull": cmd_pull, "add-video": cmd_add_video, "promote": cmd_promote,
            "pull-model": cmd_pull_model, "pick-model": cmd_pick_model,
            "relogo": cmd_relogo, "logo": cmd_logo,
            "check": cmd_check, "scores": cmd_scores, "frames": cmd_frames}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        print(__doc__)
        sys.exit(0 if len(sys.argv) < 2 else 1)
    COMMANDS[sys.argv[1]](sys.argv[2:])
