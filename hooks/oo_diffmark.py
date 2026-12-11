"""
MkDocs hook for the local preview (serve-fast.sh): marks what changed on a page.

Every block of a page that differs from a git base (default origin/master) gets
a green bar on the left. The text that was rewritten or removed shows in red and
struck through, at the start of the block that now stands in its place (for a
removed block: the next block). The comparison covers committed,
uncommitted and untracked changes, so the preview shows everything that is not
live yet. Set OO_DIFF_BASE to compare against another ref, e.g. HEAD.

Set OO_DIFF_BASE to an issue ID (e.g. OODOC-640) to see what an issue changed,
also after the push: the hook finds the commits whose message names the issue
and marks only the lines these commits last changed (git blame of the working
tree). Changes of other commits on the same file, before or after the issue,
stay unmarked, and so does a line of the issue that a later commit rewrote.
The red text is what the issue commits rewrote or removed, without the
intermediate text an earlier commit of the same issue had added.
Uncommitted changes on a page of the issue (a page its commits touched, or one
stage_issues.sh lists for it) count as the issue's last step, so a page keeps
its marks while the issue is discussed and changed before the next commit.

The red text is stripped of link targets, images and emphasis marks, and it is
carried in a data attribute that CSS shows (::before), so it never enters the
table of contents, the search index or the table cell structure.

A block is a paragraph, a heading, a list item, a table row or an image line.
Lines inside code fences, admonition titles, raw HTML and table separator rows
are never touched. The marker is an empty <span> at the start of the block's
first line, styled through :has() on its parent; unchanged pages are returned
as they are.

Registered only in the config serve-fast.sh generates (`hooks:`), never in
mkdocs.yml: the published manual stays free of markers. It runs as a hook and
not as a markdown extension (unlike oo_icons) because it needs the source path
of the page, which only on_page_markdown provides.
"""
import difflib
import html
import logging
import os
import re
import subprocess

BASE = os.environ.get("OO_DIFF_BASE", "origin/master")
ISSUE_RE = re.compile(r"^[A-Z][A-Z0-9]*-\d+$")

log = logging.getLogger("mkdocs.hooks.oo_diffmark")

PREFIX_RE = re.compile(r"^(\s*(?:#{1,6}\s+|[-*+]\s+|\d+\.\s+|>\s*|\|\s*)?)")
UNIT_START_RE = re.compile(r"^\s*(?:#{1,6}\s|[-*+]\s|\d+\.\s|\|)")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
SKIP_RE = re.compile(r"^\s*(?:!!!|\?\?\?|<|\{:|--8<--|\|?\s*:?-{3,})")

STYLE = """
<style>
.md-typeset :is(p, li, h1, h2, h3, h4, h5, h6, blockquote):has(> .oo-diff-add),
.md-typeset tr:has(> td > .oo-diff-add, > th > .oo-diff-add) {
	background: rgba(46, 158, 68, .10);
	box-shadow: -6px 0 0 #2e9e44;
}
.md-typeset .oo-diff-del::before {
	content: attr(data-old);
	display: block;
	white-space: pre-line;
	margin: 0 0 .4rem;
	padding: .2rem .5rem;
	border-left: 3px solid #d43f3a;
	background: rgba(212, 63, 58, .08);
	color: #a1322e;
	text-decoration: line-through;
	font-size: .75rem;
	font-weight: normal;
	line-height: 1.5;
}
</style>
"""

_root = None
_changed = {}  # source path relative to the repo -> base ref to compare against


def _git(*args):
	return subprocess.run(["git", "-C", _root, *args], capture_output=True, text=True).stdout


def _issue_files(issue):
	"""Map every file the issue's commits touched to the list of these commits, oldest first."""
	commits = _git("log", "--reverse", "--format=%H", "-E", f"--grep={issue}([^0-9]|$)", "HEAD").split()
	files = {}
	for commit in commits:
		for path in _git("diff-tree", "--no-commit-id", "--name-only", "-r", commit, "--", "*.md").split():
			files.setdefault(path, []).append(commit)
	# pages staged for the issue (stage_issues.sh) belong to it before their first commit
	tsv = os.path.join(_git("rev-parse", "--git-path", "info/stage-issues.tsv").strip())
	tsv = tsv if os.path.isabs(tsv) else os.path.join(_root, tsv)
	if os.path.exists(tsv):
		with open(tsv, encoding="utf-8") as fh:
			for row in fh:
				parts = row.rstrip("\n").split("\t")
				if len(parts) >= 3 and parts[0] == issue and parts[2].endswith(".md"):
					files.setdefault(parts[2], [])
	log.info(f"oo_diffmark: {issue}: {len(commits)} commits, {len(files)} pages")
	return files


def _equal_map(a, b):
	"""Map each line index of a to the index of the same line in b, where the two agree."""
	mapping = {}
	for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
		if tag == "equal":
			mapping.update(zip(range(i1, i2), range(j1, j2)))
	return mapping


def _issue_changes(rel, commits, new):
	"""Lines of new that the issue's commits last changed, and lines they removed, by position in new."""
	with open(os.path.join(_root, rel), encoding="utf-8") as fh:
		text = fh.read()
	body = _strip_meta(text).splitlines()
	offset = len(text.splitlines()) - len(body)
	# lines not committed yet on a page of the issue are work on the issue: they stay marked
	# while the issue is discussed and changed, instead of losing their mark until the commit
	wanted = set(commits) | {"0" * 40}
	own = set()
	if subprocess.run(["git", "-C", _root, "ls-files", "--error-unmatch", "--", rel], capture_output=True).returncode:
		own = set(range(len(body)))  # page not in git yet: all of it is new
	for line in _git("blame", "--porcelain", "--", rel).splitlines():
		m = re.match(r"^([0-9a-f]{40}) \d+ (\d+)", line)
		if m and m.group(1) in wanted:
			own.add(int(m.group(2)) - 1 - offset)
	to_new = _equal_map(body, new)
	added = {to_new[i] for i in own if i in to_new}

	deleted = {}
	introduced = set()  # text the issue itself added: removing it again is no change to show
	# the uncommitted state counts as one more step of the issue, after its last commit
	steps = [(f"{c}^", c) for c in commits]
	if _strip_meta(_git("show", f"HEAD:{rel}")) != _strip_meta(text):
		steps.append(("HEAD", None))
	for prev, commit in steps:
		before = _strip_meta(_git("show", f"{prev}:{rel}")).splitlines()
		after = _strip_meta(_git("show", f"{commit}:{rel}")).splitlines() if commit else body
		after_to_new = _equal_map(after, new)
		for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, before, after, autojunk=False).get_opcodes():
			# a rewrite counts only while the issue's new text still stands on the page
			kept = tag == "delete" or any(after_to_new.get(k) in added for k in range(j1, j2))
			if tag in ("replace", "delete") and kept:
				old = [line for line in before[i1:i2] if line not in introduced]
				if old:
					pos = next((after_to_new[k] for k in range(j1, len(after)) if k in after_to_new), len(new))
					deleted.setdefault(pos, []).extend(old)
			if tag in ("replace", "insert"):
				introduced.update(after[j1:j2])
	return added, deleted


def on_config(config):
	global _root, _changed
	_root = subprocess.run(
		["git", "-C", os.path.dirname(os.path.abspath(config.config_file_path)), "rev-parse", "--show-toplevel"],
		capture_output=True, text=True).stdout.strip()
	if not _root:
		_changed = {}
		return config
	if ISSUE_RE.match(BASE):
		_changed = _issue_files(BASE)
		return config
	_changed = dict.fromkeys(_git("diff", "--name-only", BASE, "--", "*.md").split(), BASE)
	_changed.update(dict.fromkeys(_git("ls-files", "--others", "--exclude-standard", "--", "*.md").split(), BASE))
	return config


def _strip_meta(text):
	if text.startswith("---\n"):
		end = text.find("\n---\n", 4)
		if end != -1:
			return text[end + 5:]
	return text


def _units(lines):
	"""Group line indexes into blocks; code fences and blank lines separate them."""
	units, cur, in_fence = [], [], False
	for idx, line in enumerate(lines):
		if FENCE_RE.match(line):
			in_fence = not in_fence
			if cur:
				units.append(cur)
			cur = []
			continue
		if in_fence:
			continue
		if not line.strip() or (UNIT_START_RE.match(line) and cur):
			if cur:
				units.append(cur)
			cur = []
		if line.strip():
			cur.append(idx)
	if cur:
		units.append(cur)
	return units


def _plain(line):
	"""Old source line as readable text: no link targets, images, emphasis or block markers."""
	if FENCE_RE.match(line) or re.match(r"^\s*\|?\s*:?-{3,}", line):
		return ""
	text = re.sub(r"!\[([^\]]*)\]\([^)]*\)(\{[^}]*\})?", lambda m: f"[Bild: {m.group(1)}]" if m.group(1) else "[Bild]", line)
	text = re.sub(r"\[([^\]]*)\]\([^)]*\)(\{[^}]*\})?", r"\1", text)
	text = re.sub(r"\{:?[^}]*\}", "", text)
	text = re.sub(r"<[^>]+>", "", text)
	text = re.sub(r"(\*\*|__|`)", "", text)
	text = re.sub(r"^\s*(?:#{1,6}\s+|[-*+]\s+|\d+\.\s+|>\s*|!!!\s*\S+\s*|\?\?\?\+?\s*\S+\s*)", "", text)
	text = re.sub(r"\s*\|\s*", " | ", text).strip(" |")
	return text.strip()


def _attr(lines):
	"""Text for a data attribute that survives Markdown, tables and HTML parsing."""
	value = html.escape("\n".join(lines), quote=True)
	for char in "|[]\\`:*_":
		value = value.replace(char, f"&#{ord(char)};")
	return value.replace("\n", "&#10;")


def _mark(line, cls, old=None):
	pre = PREFIX_RE.match(line).group(1)
	attr = f' data-old="{_attr(old)}"' if old else ""
	return f'{pre}<span class="{cls}"{attr}></span>{line[len(pre):]}'


def on_page_markdown(markdown, page, config, files):
	if not _changed:
		return markdown
	rel = os.path.relpath(page.file.abs_src_path, _root)
	if rel not in _changed:
		return markdown
	new = markdown.splitlines()

	if isinstance(_changed[rel], list):
		added, deleted = _issue_changes(rel, _changed[rel], new)
	else:
		old = _strip_meta(_git("show", f"{_changed[rel]}:{rel}")).splitlines()
		added, deleted = set(), {}
		for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
			if tag in ("replace", "insert"):
				added.update(range(j1, j2))
			if tag in ("replace", "delete"):
				deleted.setdefault(j1, []).extend(old[i1:i2])

	# the marker goes on the first line of a block that may carry inline HTML
	anchors = []
	for unit in _units(new):
		anchor = next((i for i in unit if not SKIP_RE.match(new[i])), None)
		if anchor is not None:
			anchors.append((unit, anchor))
	if not anchors:
		return markdown

	add_at, del_at = set(), {}
	for unit, anchor in anchors:
		if any(i in added for i in unit):
			add_at.add(anchor)
	for pos in sorted(deleted):
		text = [t for t in map(_plain, deleted[pos]) if t]
		if not text:
			continue
		anchor = next((a for unit, a in anchors if unit[-1] >= pos), anchors[-1][1])
		del_at.setdefault(anchor, []).extend(text)

	for idx in sorted(add_at | set(del_at)):
		line = new[idx]
		if idx in del_at:
			line = _mark(line, "oo-diff-del", del_at[idx])
		if idx in add_at:
			line = _mark(line, "oo-diff-add")
		new[idx] = line
	return "\n".join(new) + "\n" + STYLE
