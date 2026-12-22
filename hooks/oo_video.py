"""
MkDocs hook: builds the page "Kurzanleitungen im Videoformat" / "Short video guides" and
mirrors its newest video on the start pages.

Registered in mkdocs.yml (`hooks:`) and in the preview config serve-fast.sh writes. Runs
with MkDocs 1.4.3, the version of the build server.

A video is entered once, on the video page (DE and EN):
  sites/manual_how-to/docs/video_guides/video_guides(.de).md

  ## Title of the video {: #anchor}

  <!-- video: id=ukuXh_JcZ9w; length=2:12; release=21.2; for=user; role=Betreuer:innen; lang=de -->
  <img src="assets/name_de.jpg" alt="">

  One sentence with the benefit for the reader.

  **Zum Nachlesen**<br>
  [Page >](../../manual_user/...)

- The newest video stands first. It is shown large; the older ones follow as cards, grouped
  by role in the order of the page.
- id: YouTube ID. length: m:ss. release: the release the video shows. role: who it is for,
  in the language of the page. lang: language spoken in the video; if it differs from the
  page language, the page says so.
- img: preview image, path relative to the video page. It stands outside the comment so that
  bin/findReferences.py counts it as used.
- for: start pages that show the video: user, admin or user,admin.

Start pages carry the markers <!-- gen:video --> and <!-- /gen:video -->; what stands between
them is replaced on every build:
- Documentation: the newest video, whoever it is for.
- User manual, admin manual: the newest video with for=user or for=admin.
- These three show a video only while its release is the newest one with release notes.
  Without a matching video the block is empty.
- How-to: the three newest videos, without the release limit.

The player loads from youtube-nocookie.com only after a click (docs/javascripts/extra.js).
Styles: docs/stylesheets/oo-video.css.
"""
import logging
import os
import re

log = logging.getLogger("mkdocs.hooks.oo_video")

BEGIN, END = "<!-- gen:video -->", "<!-- /gen:video -->"
VIDEO_PAGE = "manual_how-to/video_guides/video_guides"  # path in the merged docs folder
VIDEO_FILE = "manual_how-to/docs/video_guides/video_guides"  # path below sites/
TARGETS = {  # start page in the merged docs folder -> (audience, number of videos)
    "index": ("all", 1),
    "manual_user/general/index": ("user", 1),
    "manual_admin/index": ("admin", 1),
    "manual_how-to/index": ("howto", 3),
}
FIELDS = ("id", "length", "release", "for", "role", "lang", "image")
IMAGE_RE = re.compile(r'<img src="([^"]+)"[^>]*>')
COMMENT_RE = re.compile(r"<!--\s*video:\s*(.*?)\s*-->", re.S)
HEAD_RE = re.compile(r"^##\s+(.*?)\s*(?:\{:\s*#([\w-]+)\s*\})?\s*$")
TEXT = {
    "de": {"new": "Neues Video", "page": "Kurzanleitungen im Videoformat", "play": "Abspielen",
           "watch": "Video ansehen", "all": "Alle Kurzanleitungen im Videoformat",
           "for": "Für", "from": "ab Release", "lang": {"en": "Video auf Englisch"},
           "note": "Mit dem Abspielen laden Sie das Video von YouTube. Dabei werden Daten an Google übertragen."},
    "en": {"new": "New video", "page": "Short video guides", "play": "Play",
           "watch": "Watch the video", "all": "All short video guides",
           "for": "For", "from": "from release", "lang": {"de": "video in German"},
           "note": "Playing the video loads it from YouTube. Data is transferred to Google."},
}


def split_page(markdown):
    """Splits the video page into (text before, [video], text after the last video)."""
    parts = re.split(r"(?m)^(?=## )", markdown)
    head, videos, tail = parts[0], [], []
    for part in parts[1:]:
        m = COMMENT_RE.search(part)
        if not m:
            tail.append(part)
            continue
        first_line, rest = part.split("\n", 1)
        data = dict(f.strip().split("=", 1) for f in m.group(1).split(";") if "=" in f)
        image = IMAGE_RE.search(rest)
        if image:
            data["image"] = image.group(1)
            rest = rest.replace(image.group(0), "", 1)
        title = HEAD_RE.match(first_line)
        missing = [f for f in FIELDS if not data.get(f)]
        if missing or not title.group(2):
            log.warning("oo_video: '%s' left out, missing: %s", first_line,
                        ", ".join(missing) or "anchor of the heading")
            continue
        body = COMMENT_RE.sub("", rest).strip().split("\n\n", 1)
        data.update(title=title.group(1), anchor=title.group(2), text=body[0].strip(),
                    more=body[1].strip() if len(body) > 1 else "")
        videos.append(data)
    return head, videos, "".join(tail)


def meta(v, lang):
    t = TEXT[lang]
    parts = [f"{t['for']} {v['role']}", f"{t['from']} {v['release']}"]
    if v["lang"] != lang:
        parts.append(t["lang"].get(v["lang"], v["lang"]))
    return f'<p class="oo-video__meta">{" · ".join(parts)}</p>'


def picture(v, image, href, button, label, extra=""):
    label = f"{label}: {v['title']}, {v['length']}".replace('"', "'")
    return (f'[![]({image})<span class="oo-video__play">{button}</span>]({href})'
            f'{{ .oo-video aria-label="{label}"{extra} }}')


def item(v, lang, level, css):
    t = TEXT[lang]
    return "\n\n".join(filter(None, [
        f'<div class="{css}" id="{v["anchor"]}" markdown>',
        picture(v, v["image"], f"https://www.youtube.com/watch?v={v['id']}",
                f"{t['play']} · {v['length']}", t["play"], f' data-yt="{v["id"]}"'),
        f'<p class="oo-video__note">{t["note"]}</p>',
        f'{level} {v["title"]} {{: #{v["anchor"]}_title}}',
        v["text"], meta(v, lang), v["more"], "</div>"]))


def video_page(markdown, lang):
    head, videos, tail = split_page(markdown)
    if not videos:
        return markdown
    out = [head.rstrip(), item(videos[0], lang, "##", "oo-vitem")]
    roles = {}
    for v in videos[1:]:
        roles.setdefault(v["role"], []).append(v)
    for role, group in roles.items():
        out += [f"## {TEXT[lang]['for']} {role}", '<div class="oo-vcards" markdown>',
                *[item(v, lang, "###", "oo-vitem oo-vcard") for v in group], "</div>"]
    return "\n\n".join(out + [tail])


def newest_release(sites, lang):
    suffix = r"\.de\.md" if lang == "de" else r"\.md"
    found = [re.fullmatch(r"Release_notes_(\d+)\.(\d+)" + suffix, f)
             for f in os.listdir(os.path.join(sites, "release_notes", "docs"))]
    return max((int(m.group(1)), int(m.group(2))) for m in found if m)


def teaser(sites, page, lang, audience, count):
    suffix = ".de.md" if lang == "de" else ".md"
    with open(os.path.join(sites, VIDEO_FILE + suffix), encoding="utf-8") as f:
        videos = split_page(f.read())[1]
    first = videos[0]["anchor"] if videos else None
    if audience in ("user", "admin"):
        videos = [v for v in videos if audience in re.split(r"\s*,\s*", v["for"])]
    if audience != "howto":
        newest = newest_release(sites, lang)
        videos = [v for v in videos if tuple(map(int, v["release"].split("."))) >= newest]
    t, base = TEXT[lang], os.path.dirname(page) or "."
    target = os.path.relpath(VIDEO_PAGE + suffix, base)
    icon = '<i class="o_icon o_icon_start" aria-hidden="true"></i>'
    out = []
    for n, v in enumerate(videos[:count]):
        href = target if v["anchor"] == first else f"{target}#{v['anchor']}"
        image = os.path.relpath(os.path.join(os.path.dirname(VIDEO_PAGE), v["image"]), base)
        kicker = t["page"] if audience == "howto" else t["new"]
        links = f"[{icon} {t['watch']}]({href})"
        if n == min(count, len(videos)) - 1:
            links += f" [{icon} {t['all']}]({target})"
        out += ['<div class="oo-vteaser" markdown>', picture(v, image, href, v["length"], t["watch"]),
                '<div markdown>',
                f'<p class="oo-vteaser__kicker">{kicker}</p>' if n == 0 else "",
                f"<h2>{v['title']}</h2>", v["text"], meta(v, lang),
                f'<p class="oo-vteaser__links" markdown>{links}</p>', "</div>", "</div>"]
    return "\n\n".join(filter(None, out))


def on_page_markdown(markdown, page, config, files):
    src = page.file.src_path.replace(os.sep, "/")
    lang = "de" if src.endswith(".de.md") else "en"
    name = re.sub(r"(\.de)?\.md$", "", src)
    if name == VIDEO_PAGE:
        return video_page(markdown, lang)
    start, end = markdown.find(BEGIN), markdown.find(END)
    if name not in TARGETS or start < 0 or end < start:
        return markdown
    sites = os.path.join(os.path.dirname(os.path.abspath(config["config_file_path"])), "sites")
    try:
        block = teaser(sites, src, lang, *TARGETS[name])
    except Exception as e:  # never break the build over the video block
        log.warning("oo_video: %s not filled: %s", src, e)
        block = ""
    return markdown[:start + len(BEGIN)] + "\n\n" + block + "\n\n" + markdown[end:]
