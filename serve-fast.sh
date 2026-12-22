#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

SITE="${1:-manual_user}"
LANG="${2:-en}"
PORT="${3:-8000}"

case "$SITE" in
	manual_user)        SECTION="User manual" ;;
	manual_admin)        SECTION="Admin manual" ;;
	manual_how-to)        SECTION="How to" ;;
	manual_dev)        SECTION="Developer cookbook" ;;
	release_notes)        SECTION="Release notes" ;;
	reference_glossary)        SECTION="Reference glossary" ;;
	*)
		echo "Unknown site: $SITE" >&2
		echo "Valid sites: manual_user manual_admin manual_how-to manual_dev release_notes reference_glossary" >&2
		exit 1
		;;
esac

case "$LANG" in
	en)
		DEFAULT_LANG=en
		DEFAULT_LANGUAGE_ONLY=true
		SEARCH_LANGS="        - en"
		;;
	de)
		DEFAULT_LANG=de
		DEFAULT_LANGUAGE_ONLY=true
		SEARCH_LANGS="        - de"
		;;
	all)
		DEFAULT_LANG=en
		DEFAULT_LANGUAGE_ONLY=false
		SEARCH_LANGS="        - en
        - de"
		;;
	*)
		echo "Unknown lang: $LANG (use en, de or all)" >&2
		exit 1
		;;
esac

# Invoke mkdocs through the venv interpreter (python -m mkdocs) rather than the
# venv/bin/mkdocs console script: a venv that was moved to a different path has a
# stale absolute interpreter path baked into that script's shebang, which breaks
# it ("bad interpreter"). The python3 symlink points at the base interpreter and
# survives the move, so -m mkdocs keeps working.
if [ -x "venv/bin/python3" ] && [ -e "venv/bin/mkdocs" ]; then
	PYTHON=(venv/bin/python3)
	MKDOCS=(venv/bin/python3 -m mkdocs)
elif [ -x ".venv/bin/python3" ] && [ -e ".venv/bin/mkdocs" ]; then
	PYTHON=(.venv/bin/python3)
	MKDOCS=(.venv/bin/python3 -m mkdocs)
elif command -v mkdocs >/dev/null 2>&1; then
	MKDOCS=(mkdocs)
	PYTHON=(python3)
elif command -v uv >/dev/null 2>&1; then
	# No venv and no global mkdocs, but uv is available: run everything through
	# an ephemeral, cached environment built straight from requirements.txt.
	# Needs zero setup and reuses uv's cache on subsequent runs.
	MKDOCS=(uv run --with-requirements requirements.txt mkdocs)
	PYTHON=(uv run --with-requirements requirements.txt python3)
else
	echo "ERROR: mkdocs not found." >&2
	echo "Either create a local venv:  python3 -m venv venv && venv/bin/pip install -r requirements.txt" >&2
	echo "or install mkdocs globally:  pip3 install -r requirements.txt" >&2
	echo "or install uv:               https://docs.astral.sh/uv/" >&2
	exit 1
fi

# The generated config re-declares the whole i18n plugin block (needed to
# override default_language/default_language_only), which would otherwise
# silently drop mkdocs.yml's nav_translations mapping -- MkDocs does not
# deep-merge plugin lists on INHERIT, it replaces them wholesale. Pull the
# mapping live from mkdocs.yml instead of duplicating it here, so there is a
# single source of truth and no risk of drift.
NAV_TRANSLATIONS=$("${PYTHON[@]}" -c "
import yaml
with open('mkdocs.yml') as f:
	cfg = yaml.load(f, Loader=yaml.Loader)
for p in cfg['plugins']:
	if isinstance(p, dict) and 'i18n' in p:
		nt = p['i18n'].get('nav_translations')
		if nt:
			print(yaml.dump({'nav_translations': nt}, allow_unicode=True, default_flow_style=False, width=1000), end='')
" | sed 's/^/      /')

# The port is part of the name: two servers for the same site and language must
# not share (and on exit delete) one config file.
CONFIG="mkdocs.local.${SITE}.${LANG}.${PORT}.yml"
trap 'rm -f "$CONFIG"' EXIT

# The preview marks every block that differs from origin/master (committed,
# uncommitted or untracked), see hooks/oo_diffmark.py. Set OO_DIFF_BASE to
# compare against another ref, or to an issue ID (e.g. OODOC-640) to mark what
# the commits of that issue changed, also after the push.
# The "last update" date of the pages costs build time and is off; set
# OO_PAGE_DATE=1 to show it.
PAGE_DATE=""
if [ "${OO_PAGE_DATE:-}" = "1" ]; then
	PAGE_DATE="  - git-revision-date-localized"
fi

cat > "$CONFIG" <<EOF
INHERIT: mkdocs.yml

hooks:
  - hooks/oo_news.py
  - hooks/oo_title.py
  - hooks/oo_video.py
  - hooks/oo_diffmark.py

plugins:
  - monorepo
  - i18n:
      default_language: ${DEFAULT_LANG}
      default_language_only: ${DEFAULT_LANGUAGE_ONLY}
      languages:
        en:
          name: English
          build: true
        de:
          name: Deutsch
          build: true
${NAV_TRANSLATIONS}
${PAGE_DATE}
  - search:
      lang:
${SEARCH_LANGS}

nav:
  - Start:
    - Overview: index.md
  - ${SECTION}: '!include ./sites/${SITE}/mkdocs.yml'
  - '': '!include ./sites/en/mkdocs.yml'
  - '': '!include ./sites/de/mkdocs.yml'
EOF

echo "Serving ${SITE} (lang=${LANG}) on port ${PORT} via ${CONFIG} (using ${MKDOCS[*]}), changes marked against ${OO_DIFF_BASE:-origin/master} ..."
"${MKDOCS[@]}" serve -f "$CONFIG" --dirtyreload --dev-addr "127.0.0.1:${PORT}"
