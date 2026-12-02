"""Write site/d/<id>.html: one small page per debate, for link previews in chat apps.

Send (site/thread.js) links to these pages. Each page carries the debate's question as
og:title and its summary (at most 200 characters, cut at a word: preview_text) as og:description, then sends the browser on to the debate in the
site at once: ../index.html with the link's hash (a group, #g=..., or a thread, #t=...), else
#/debate/<id>. The query
?loading=<title> lets the site's loading line name the debate (round 33); ?d=<id> lets the site
open this debate when the link's hash is cut off (round 36).
d/party.html is the same kind of page for the old invite links of the party (removed 2026-12-02),
without a debate: the site opens them as a shared view (compare.js parseInvite).
export.py calls write_stubs, so the pages stay in step with site/data.js."""
import json
from html import escape
from pathlib import Path

DIR = Path(__file__).parent / "site" / "d"
SITE_NAME = "A White Whale"


def target(debate_id):
    """The site page a bare stub link opens: the debate's first claim."""
    return f"../index.html#/debate/{debate_id}"


# Previews cut a long description (round 45: 112 summaries ran past 200 characters).
PREVIEW_MAX = 200


def preview_text(text, limit=PREVIEW_MAX):
    """Text for a link preview: whole when it fits in limit characters, else cut at the last word
    boundary that leaves room for «…» (trailing commas and the like dropped)."""
    if len(text) <= limit:
        return text
    cut = text[:limit].rsplit(" ", 1)[0].rstrip(",;:.—-")
    return cut + "…"


def stub(d):
    """The HTML of debate d's stub page (d: a debate of the export)."""
    q, s, url = escape(d["question"]), escape(preview_text(d["summary"])), target(d["id"])
    # The title for the site's loading line (?loading=): a JS string that cannot end the script.
    title = json.dumps(d["title"]).replace("<", "\\u003c")
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>{q} · {SITE_NAME}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{s}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{q}">
<meta property="og:description" content="{s}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{q}">
<meta name="twitter:description" content="{s}">
<link rel="canonical" href="{d["id"]}.html">
<link rel="icon" href="data:,">
<script>const q = new URLSearchParams(location.search); q.set("loading", {title}); q.set("d", "{d["id"]}");
location.replace("../index.html?" + q + (location.hash.length > 1 ? location.hash : "#/debate/{d["id"]}"));</script>
<noscript><meta http-equiv="refresh" content="0; url={url}"></noscript>
</head><body><p><a href="{url}">{q}</a></p></body></html>
"""


PARTY_TITLE = f"A friend's answers on {SITE_NAME}"
PARTY_TEXT = ("A friend sent their answers on the big questions of philosophy. "
              "Open it to see where your views agree and where they split.")


def party_stub():
    """The HTML of site/d/party.html, the preview page of old invite links (round 38): it passes the
    hash (#party=...) on to the site, which shows the sender's answers as a shared view."""
    t, s = escape(PARTY_TITLE), escape(PARTY_TEXT)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>{t}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{s}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{s}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{s}">
<link rel="canonical" href="party.html">
<link rel="icon" href="data:,">
<script>location.replace("../index.html" + location.search + location.hash);</script>
<noscript><meta http-equiv="refresh" content="0; url=../index.html"></noscript>
</head><body><p><a href="../index.html">{t}</a></p></body></html>
"""


def write_stubs(debates):
    """Writes one stub page per debate into site/d/, and the invite page party.html."""
    DIR.mkdir(exist_ok=True)
    for d in debates:
        (DIR / f"{d['id']}.html").write_text(stub(d))
    (DIR / "party.html").write_text(party_stub())
