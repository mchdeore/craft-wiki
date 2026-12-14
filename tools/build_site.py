#!/usr/bin/env python3
"""Build the CRAFT landing page (index.html) from _data/features.json.

Usage (from anywhere):
    python3 tools/build_site.py            # writes index.html at the repo root
    python3 tools/build_site.py --stub     # ignore the manifest, use a tiny stub

The page is plain static HTML with relative paths, so it previews with
`python3 -m http.server` from the repo root and works under /craft-wiki/ on
GitHub Pages. It starts with Jekyll front matter (layout: null) so Pages
serves it as-is. Do not put Liquid markers in any text here.

Manifest shape (owned by the clips lane):
{
  "features": [
    {"id", "group", "title", "pitch", "status": "Built|Demo|Next",
     "clip": "clips/<id>.mp4" | null, "poster": "clips/<id>.jpg",
     "docs": "<page>.md#anchor", "source": "..."}
  ],
  "groups": [{"name", "tagline"}],          # optional: order and taglines
  "demo": {"src", "poster", "title", "note"} # optional: the product demo film
}
"""
import html
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(ROOT, "_data", "features.json")
OUT = os.path.join(ROOT, "index.html")

REPO_URL = "https://github.com/mchdeore/craft-wiki"
LICENSE_URL = REPO_URL + "/blob/main/LICENSE"
DOCS_HOME = "README.html"
OWNER = "Marc Etienne Chedore (mchdeore)"
YEAR = "2026"

STATUS = {
    "Built": ("built", "Built", "Works in CRAFT today."),
    "Demo": ("demo", "Demo", "Staged for the demo; being built."),
    "Next": ("next", "Next", "Prototype shown in the demo; not in the product yet."),
}

# Taglines used when the manifest gives none for a group.
GROUP_TAGLINES = {
    "See your whole program": "Every file, its owner and what it was built from, on one map.",
    "Know where every number came from": "Numbers keep their source, their Version and their owner wherever they go.",
    "Sprout does the tedious part": "An assistant that cites its sources, asks before it acts and waits for your yes.",
    "Work together without losing track": "Drafts, Posts, sign-offs and notes stay on the work, not in email.",
    "Graph": "See every file, who owns it and what it was built from, on one map.",
    "Map": "See every file, who owns it and what it was built from, on one map.",
    "Data": "Bring data in safely and turn it into tables your team can trust.",
    "Notebooks": "Write the math, run the code and share the answer as a Version.",
    "Analysis": "Write the math, run the code and share the answer as a Version.",
    "Sprout": "An assistant that cites its sources and waits for your yes.",
    "Documents": "Word and Excel files that stay tied to the numbers inside them.",
    "Office files": "Word and Excel files that stay tied to the numbers inside them.",
    "Versions": "Nothing changes until you Post, and every Post can be undone.",
    "Change": "When a source moves, everything downstream knows.",
    "Review": "Re-run, approve and seal the exact record the board sees.",
    "Planning": "Schedules and change requests that point to their proof.",
    "Cost": "Estimates that pull the latest numbers, not last month's copy.",
    "Trace": "Follow any number back to the test it came from.",
}

STUB = {
    "features": [
        {"id": "graph-cards", "group": "Graph", "title": "Every file wears its status",
         "pitch": "Version, owner and tags on every card, so you know where things stand without a click.",
         "status": "Demo", "clip": None, "poster": "poster.jpg", "docs": "graph.md", "source": "stub"},
        {"id": "safe-upload", "group": "Data", "title": "Drop in data, opened safely",
         "pitch": "Every upload is read in an isolated machine with no network.",
         "status": "Built", "clip": None, "poster": "poster.jpg", "docs": "machines.md", "source": "stub"},
        {"id": "sprout-cites", "group": "Sprout", "title": "Answers that show their sources",
         "pitch": "Check any claim against the exact cells behind it.",
         "status": "Next", "clip": None, "poster": None, "docs": "sprout.md", "source": "stub"},
    ]
}

HOW_IT_WORKS = [
    ("Objects", "Documents, Word and Excel files, tables, notebooks and conversations live in one library, each with an owner.", "spaces.html"),
    ("Versions", "You work in a Draft. Nothing reaches the team until you Post, and every Post is a Version you can go back to.", "spaces.html#versions-and-restore"),
    ("Links", "Link a paragraph, row or cell to its source. When the source changes, the link is marked.", "spaces.html#links-and-tags"),
    ("Sprout", "The assistant reads only what you may read, cites what it used and proposes changes you accept or decline.", "sprout.html"),
]

WORKS_WITH = ["Word files", "Excel files", "PDFs", "Python notebooks", "SQL tables"]


def esc(s):
    return html.escape(str(s or ""), quote=True)


def slug(s):
    out = "".join(c.lower() if c.isalnum() else "-" for c in str(s))
    while "--" in out:
        out = out.replace("--", "-")
    return out.strip("-") or "group"


def docs_href(ref):
    """Turn a wiki page reference (page.md#anchor) into its Pages URL."""
    if not ref:
        return DOCS_HOME
    ref = str(ref).strip()
    if ref.startswith(("http://", "https://")):
        return ref
    page, _, anchor = ref.partition("#")
    if page.endswith(".md"):
        page = page[:-3] + ".html"
    if page in ("", "README.html", "index.html"):
        page = DOCS_HOME
    return page + ("#" + anchor if anchor else "")


def exists(rel):
    return bool(rel) and os.path.isfile(os.path.join(ROOT, rel))


def load_manifest(stub):
    if stub or not os.path.isfile(MANIFEST):
        if not stub:
            print("note: %s not found, building from the stub" % MANIFEST, file=sys.stderr)
        return STUB
    with open(MANIFEST, encoding="utf-8") as f:
        return json.load(f)


def group_order(data):
    feats = data.get("features", [])
    groups = []
    taglines = {}
    for g in data.get("groups") or []:
        name = g.get("name") if isinstance(g, dict) else g
        if name and name not in groups:
            groups.append(name)
            if isinstance(g, dict) and g.get("tagline"):
                taglines[name] = g["tagline"]
    for f in feats:
        if f.get("group") and f["group"] not in groups:
            groups.append(f["group"])
    out = []
    for name in groups:
        members = [f for f in feats if f.get("group") == name]
        if members:
            out.append((name, taglines.get(name) or GROUP_TAGLINES.get(name, ""), members))
    return out


def pill(status):
    cls, label, _ = STATUS.get(status, STATUS["Next"])
    return '<span class="pill pill-%s" title="%s">%s</span>' % (cls, esc(STATUS.get(status, STATUS["Next"])[2]), label)


def media(f, lead=False):
    clip = f.get("clip")
    poster = f.get("poster")
    title = f.get("title", "")
    has_poster = exists(poster)
    if clip and exists(clip):
        return (
            # The poster is a lazy <img> over the video, not a poster attribute, so the
            # browser only fetches posters near the screen; it hides once the clip plays.
            '<div class="media"><video class="clip" muted loop playsinline preload="none" data-src="%s" aria-label="%s"></video>'
            '%s<button class="clip-play" type="button" aria-label="Play %s"><span></span></button></div>'
            % (esc(clip), esc(title),
               '<img class="poster" src="%s" alt="" loading="lazy" decoding="async">' % esc(poster) if has_poster else "",
               esc(title))
        )
    if has_poster:
        return '<div class="media"><img src="%s" alt="%s" loading="lazy" decoding="async"><span class="still">Still image; clip coming</span></div>' % (esc(poster), esc(title))
    label = "Coming next" if f.get("status") == "Next" else "Clip coming soon"
    return '<div class="media media-empty"><span>%s</span></div>' % label


def feature_card(f, lead=False):
    fid = esc(f.get("id") or slug(f.get("title", "")))
    cls = "feat feat-lead" if lead else "feat"
    return (
        '<article class="%s" id="f-%s">%s'
        '<div class="feat-body">%s<h3>%s</h3><p>%s</p>'
        '<a class="more" href="%s">Read more <span aria-hidden="true">&rarr;</span></a></div></article>'
        % (cls, fid, media(f, lead), pill(f.get("status")), esc(f.get("title")), esc(f.get("pitch")), esc(docs_href(f.get("docs"))))
    )


def group_section(i, name, tagline, members):
    gid = "g-" + slug(name)
    counts = {}
    for f in members:
        counts[f.get("status")] = counts.get(f.get("status"), 0) + 1
    lead, rest = members[0], members[1:]
    alt = " alt" if i % 2 else ""
    parts = [
        '<section class="group%s" id="%s"><div class="wrap">' % (alt, gid),
        '<div class="group-head"><p class="eyebrow">Part %d</p><h2>%s</h2>%s</div>'
        % (i + 1, esc(name), '<p class="lede">%s</p>' % esc(tagline) if tagline else ""),
        feature_card(lead, lead=True),
    ]
    if rest:
        parts.append('<div class="grid">%s</div>' % "".join(feature_card(f) for f in rest))
    parts.append("</div></section>")
    return "".join(parts)


def demo_block(data):
    d = data.get("demo") or {}
    src = d.get("src")
    if not (src and exists(src)):
        return "", ""
    poster = d.get("poster")
    section = (
        '<section class="demo" id="demo"><div class="wrap narrow">'
        '<p class="eyebrow">Product demo</p><h2>%s</h2>'
        '<div class="film"><video controls playsinline preload="none"%s aria-label="%s"><source src="%s" type="video/mp4"></video></div>'
        '<p class="film-note">%s</p></div></section>'
        % (
            esc(d.get("title") or "Watch the product demo"),
            ' poster="%s"' % esc(poster) if exists(poster) else "",
            esc(d.get("title") or "CRAFT product demo"),
            esc(src),
            esc(d.get("note") or "Recorded in CRAFT. Features marked Demo are staged for the recording; assistant replies are scripted."),
        )
    )
    button = '<a class="btn btn-ghost" href="#demo">Watch the product demo</a>'
    return section, button


def build(data):
    groups = group_order(data)
    feats = [f for _, _, m in groups for f in m]
    total = {k: sum(1 for f in feats if f.get("status") == k) for k in STATUS}
    demo_section, demo_button = demo_block(data)

    nav_groups = "".join(
        '<a href="#g-%s">%s <span>%d</span></a>' % (slug(n), esc(n), len(m)) for n, _, m in groups
    )
    legend = "".join(
        '<li>%s<span>%s</span></li>' % (pill(k), esc(v[2])) for k, v in STATUS.items()
    )
    how = "".join(
        '<li><span class="step">%d</span><h3>%s</h3><p>%s</p><a href="%s">Learn how <span aria-hidden="true">&rarr;</span></a></li>'
        % (i + 1, esc(t), esc(p), esc(h)) for i, (t, p, h) in enumerate(HOW_IT_WORKS)
    )
    works = "".join("<li>%s</li>" % esc(w) for w in WORKS_WITH)
    sections = "".join(group_section(i, n, t, m) for i, (n, t, m) in enumerate(groups))

    page = """---
layout: null
---
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CRAFT: every number knows where it came from</title>
<meta name="description" content="CRAFT is one shared library for engineering, planning and finance teams, where every file is versioned and every result is linked to the inputs it came from.">
<meta property="og:title" content="CRAFT: every number knows where it came from">
<meta property="og:image" content="https://mchdeore.github.io/craft-wiki/assets/film-poster.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="topbar"><div class="wrap topbar-in">
  <a class="brand" href="./" aria-label="CRAFT home"><span class="mark" aria-hidden="true"></span>CRAFT</a>
  <nav class="links" aria-label="Main">
    <a href="#features">Features</a>
    <a href="#watch">Watch</a>
    <a href="__DOCS__">Official documentation</a>
  </nav>
  <a class="btn btn-small" href="__DOCS__">Read the docs</a>
</div></header>

<main id="main">
<section class="hero" id="top"><div class="wrap">
  <p class="kicker">For engineering, planning and finance teams</p>
  <h1>Every number knows <br>where it came from.</h1>
  <p class="sub">CRAFT is one shared library for your program's files. Every change is a Version, every result links back to its inputs, and when a source moves, everyone downstream knows.</p>
  <div class="cta-row">
    <a class="btn" href="#features">See the features</a>
    <a class="btn btn-ghost" href="__DOCS__">Read the official documentation</a>
    __DEMO_BUTTON__
  </div>
</div>
<div class="wrap wide" id="watch">
  <div class="film has-play">
    <button class="film-play" type="button" aria-label="Play Torvek's Big Day"><span class="tri" aria-hidden="true"></span><span class="lbl">Watch the film <em>5 min</em></span></button>
    <video controls playsinline preload="none" poster="assets/film-poster.jpg" aria-label="Torvek's Big Day">
      <source src="torveks-big-day-2k.mp4" type="video/mp4">
      <a href="torveks-big-day-2k.mp4">Torvek's Big Day, as a file</a>
    </video>
  </div>
  <p class="film-note"><strong>Torvek's Big Day</strong> &middot; a five-minute story film about the idea of CRAFT. Its screens are drawn for the story, not recorded from the product.</p>
</div></section>

<section class="works"><div class="wrap">
  <p>Works with the files your team already uses</p>
  <ul>__WORKS__</ul>
</div></section>

__DEMO_SECTION__

<section class="how" id="how"><div class="wrap">
  <div class="section-head"><p class="eyebrow">How it works</p><h2>Four ideas, one library.</h2></div>
  <ol class="how-list">__HOW__</ol>
</div></section>

<section class="features-intro" id="features"><div class="wrap">
  <div class="section-head"><p class="eyebrow">Features</p><h2>From a hot-fire test to a board decision, in one place.</h2>
  <p class="lede">Every clip below is a screen recording of CRAFT's demo build, following one fictional program from an engineer's first result to the director's sign-off. Assistant replies in the clips are scripted, and each feature says where it really stands: __COUNTS__.</p></div>
  <ul class="legend">__LEGEND__</ul>
  <nav class="group-nav" aria-label="Feature groups">__NAV_GROUPS__</nav>
</div></section>

__SECTIONS__

<section class="closing"><div class="wrap narrow">
  <h2>Everything else is in the official documentation.</h2>
  <p>How each feature works, what is built, what is next and why each decision was made.</p>
  <div class="cta-row center">
    <a class="btn btn-light" href="__DOCS__">Read the official documentation</a>
    <a class="btn btn-ghost-light" href="__REPO__">View it on GitHub</a>
  </div>
</div></section>
</main>

<footer class="footer"><div class="wrap footer-in">
  <div class="brand small"><span class="mark" aria-hidden="true"></span>CRAFT</div>
  <p class="legal">Copyright &copy; __YEAR__ __OWNER__. All rights reserved.</p>
  <nav aria-label="Footer"><a href="__DOCS__">Official documentation</a><a href="__REPO__">GitHub</a><a href="__LICENSE__">License</a></nav>
</div></footer>
<script src="assets/site.js" defer></script>
</body>
</html>
"""
    counts = ", ".join(
        "%d %s" % (total[k], {"Built": "built", "Demo": "staged for the demo", "Next": "next"}[k])
        for k in STATUS if total[k]
    ) or "no features yet"
    repl = {
        "__DOCS__": DOCS_HOME,
        "__REPO__": REPO_URL,
        "__LICENSE__": LICENSE_URL,
        "__YEAR__": YEAR,
        "__OWNER__": esc(OWNER),
        "__DEMO_BUTTON__": demo_button,
        "__DEMO_SECTION__": demo_section,
        "__WORKS__": works,
        "__HOW__": how,
        "__COUNTS__": esc(counts),
        "__LEGEND__": legend,
        "__NAV_GROUPS__": nav_groups,
        "__SECTIONS__": sections,
    }
    for k, v in repl.items():
        page = page.replace(k, v)
    if "{{" in page or "{%" in page:
        raise SystemExit("Liquid markers found in the page; Jekyll would process them")
    return page, len(feats), total


def main():
    stub = "--stub" in sys.argv
    data = load_manifest(stub)
    page, n, total = build(data)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(page)
    print("wrote %s: %d features (%s)" % (os.path.relpath(OUT, ROOT), n, ", ".join("%s %d" % kv for kv in total.items())))


if __name__ == "__main__":
    main()
