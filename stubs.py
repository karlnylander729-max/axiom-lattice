"""Write site/d/<id>.html: one small page per debate, for link previews in chat apps.

Send (site/thread.js) links to these pages. Each page carries the debate's question as
og:title and its summary as og:description, then sends the browser on to the debate in the
site at once: ../index.html with the link's hash (a thread, #t=...), else #/debate/<id>.
export.py calls write_stubs, so the pages stay in step with site/data.js."""
from html import escape
from pathlib import Path

DIR = Path(__file__).parent / "site" / "d"


def target(debate_id):
    """The site page a bare stub link opens: the debate's first claim."""
    return f"../index.html#/debate/{debate_id}"


def stub(d):
    """The HTML of debate d's stub page (d: a debate of the export)."""
    q, s, url = escape(d["question"]), escape(d["summary"]), target(d["id"])
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>{q} · Atlas of arguments</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{s}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Atlas of arguments">
<meta property="og:title" content="{q}">
<meta property="og:description" content="{s}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{q}">
<meta name="twitter:description" content="{s}">
<link rel="canonical" href="{d["id"]}.html">
<link rel="icon" href="data:,">
<script>location.replace("../index.html" + location.search + (location.hash.length > 1 ? location.hash : "#/debate/{d["id"]}"));</script>
<noscript><meta http-equiv="refresh" content="0; url={url}"></noscript>
</head><body><p><a href="{url}">{q}</a></p></body></html>
"""


def write_stubs(debates):
    """Writes one stub page per debate into site/d/."""
    DIR.mkdir(exist_ok=True)
    for d in debates:
        (DIR / f"{d['id']}.html").write_text(stub(d))
