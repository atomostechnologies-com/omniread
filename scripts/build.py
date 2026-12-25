#!/usr/bin/env python3
"""Check the skill and build every download and generated page asset.

    python scripts/build.py           # write
    python scripts/build.py --check   # change nothing; fail if anything is stale or invalid (CI)

  docs/downloads/atomos-omniread.zip         skill folder at the ZIP root (Claude, ChatGPT, coding agents)
  docs/downloads/atomos-omniread-gemini.zip  SKILL.md at the ZIP root (Gemini)
  docs/downloads/atomos-omniread.md          one Markdown file (DeepSeek chat, any assistant)
  docs/downloads/omniread.py                 the tool on its own
  docs/assets/shield.json                    the shield's rules, exported for the page
  docs/assets/clip-button.txt                the clip button as a bookmark address
"""
from __future__ import annotations

import io
import json
import re
import sys
import urllib.parse
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "atomos-omniread"
DOCS = ROOT / "docs"
sys.path.insert(0, str(SKILL / "scripts"))
import omniread  # noqa: E402


def files() -> list:
    found = [p for p in SKILL.rglob("*") if p.is_file() and "__pycache__" not in p.parts]
    return sorted(found, key=lambda p: p.relative_to(SKILL).as_posix())      # paths sort differently on Windows


def zipped(prefix: str) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for p in files():
            info = zipfile.ZipInfo(prefix + p.relative_to(SKILL).as_posix(), date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o755 if p.suffix == ".py" else 0o644) << 16
            zf.writestr(info, p.read_bytes())
    return buf.getvalue()


def members(data: bytes) -> list:
    """Names and contents; compressed bytes differ between zlib versions."""
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        return [(i.filename, i.external_attr, zf.read(i)) for i in zf.infolist()]


def one_file() -> str:
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    head, _, body = text[4:].partition("\n---\n")
    about = re.search(r"^description: (.*)$", head, re.M).group(1)
    body = re.sub(r"\[references/([\w.-]+)\]\(references/[\w.-]+\)", r'the section "Reference: \1" below', body.strip())
    parts = [f"<!-- Atomos Omniread {omniread.VERSION}, one-file edition. {omniread.SITE} -->", body,
             "**How to use this file.** Attach it to a chat with any assistant, or add it to a project's files. Then paste a clip, or ask your question. "
             f"The script it mentions is one file: {omniread.SITE}downloads/omniread.py", f"**When to use.** {about}", "---"]
    first, rest = parts[1].split("\n", 1)
    parts[1:2] = [first + "\n\n*Free and open source from Atomos Technologies, a software and AI engineering company: https://atomostechnologies.com*", rest.strip()]
    parts = [parts[0], parts[1], parts[3], parts[4], parts[5], parts[2], "---"]
    for p in sorted((SKILL / "references").glob("*.md")):
        t = re.sub(r"\[([\w.-]+\.md)\]\([\w.-]+\.md\)", r'the section "Reference: \1"', p.read_text(encoding="utf-8"))
        parts.append(f"# Reference: {p.name}\n\n" + re.sub(r"^#", "##", t.split("\n", 1)[1].strip(), flags=re.M))
    return "\n\n".join(parts) + "\n"


def button() -> str:
    """The clip source with comments and line breaks removed. No statement in it relies on a line break."""
    js = (DOCS / "assets" / "clip.js").read_text(encoding="utf-8")
    js = re.sub(r"/\*.*?\*/", "", js, flags=re.S)
    return "javascript:" + urllib.parse.quote(" ".join(line.strip() for line in js.splitlines() if line.strip()), safe="~()*!.'-_;/?:@&=+$,")


def outputs() -> dict:
    return {"downloads/atomos-omniread.zip": zipped("atomos-omniread/"), "downloads/atomos-omniread-gemini.zip": zipped(""),
            "downloads/atomos-omniread.md": one_file().encode(), "downloads/omniread.py": (SKILL / "scripts" / "omniread.py").read_bytes(),
            "assets/shield.json": (json.dumps(omniread.SHIELD, indent=1) + "\n").encode(), "assets/clip-button.txt": (button() + "\n").encode()}


def problems() -> list:
    out = []
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    head, _, body = text[4:].partition("\n---\n")
    name, about = re.search(r"^name: (.*)$", head, re.M).group(1), re.search(r"^description: (.*)$", head, re.M).group(1)
    if name != SKILL.name or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        out.append("SKILL.md: name is not valid or does not match the folder")
    if not 1 <= len(about) <= 1024 or re.search(r'[<>"]', about) or ": " in about:
        out.append(f"SKILL.md: description is not valid ({len(about)} characters)")
    if len(text.splitlines()) > 500:
        out.append("SKILL.md is over 500 lines")
    if "https://atomostechnologies.com" not in body:
        out.append("SKILL.md is missing the Atomos Technologies credit")
    for p in files():
        if p.suffix == ".md":
            t = p.read_text(encoding="utf-8")
            if re.search(r"\b(?:Claude|ChatGPT|Gemini|DeepSeek)\b", t):
                out.append(f"{p.name}: names one assistant; the skill has to work in any")
            for link in re.findall(r"\]\(([^)#\s]+)\)", t):
                if not link.startswith("http") and not (p.parent / link).exists():
                    out.append(f"{p.name}: broken link {link}")
    versions = {omniread.VERSION, json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))["version"],
                re.search(r'^version = "(.*)"$', (ROOT / "pyproject.toml").read_text(encoding="utf-8"), re.M).group(1), re.search(r'version: "(.*)"', head).group(1)}
    if len(versions) != 1:
        out.append(f"version numbers disagree: {sorted(versions)}")
    page = DOCS / "index.html"
    if page.exists() and button() not in page.read_text(encoding="utf-8").replace("&amp;", "&"):
        out.append("docs/index.html has an old clip button")
    return out


def main() -> int:
    check, bad = "--check" in sys.argv, []
    built = outputs()
    page = DOCS / "index.html"
    if page.exists() and not check:
        t = page.read_text(encoding="utf-8")
        page.write_bytes(re.sub(r'(id="button" href=")[^"]*"', lambda m: m.group(1) + button().replace("&", "&amp;") + '"', t).encode("utf-8"))
    for name, data in built.items():
        path = DOCS / name
        same = path.exists() and (members(path.read_bytes()) == members(data) if name.endswith(".zip") else path.read_bytes() == data)
        if same:
            continue
        if check:
            bad.append(f"stale: docs/{name} (run scripts/build.py)")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    bad += problems()
    print("\n".join("x " + b for b in bad) or f"ok: Atomos Omniread {omniread.VERSION}, {len(built)} files built")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
