#!/usr/bin/env python3
"""Check the site before it is published: links, anchors, labels, sizes and private detail.

Usage: python3 tools/check_site.py       (prints each problem; exits 1 if there is any)
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_BYTES = 100 * 1000 * 1000                  # GitHub refuses larger files
STATUSES = {"Built", "Preview", "Next"}
PRIVATE = {
    "an issue number": r"(?<![\w&/])#\d{2,}\b",
    "a path in the code": r"\b(?:app|web/src|deploy|scripts|machine)/[\w./-]+|\b\w+\.(?:jsx|yaml)\b",
    "a bot command": r"(?<!\w)/agent\b",
    "an email address": r"[\w.+-]+@[\w-]+\.[a-z]{2,}",
    "a network address": r"\b\d{1,3}(?:\.\d{1,3}){3}\b|\blocalhost\b|\b[\w-]+\.local\b",
    "a retired word": r"\b(?:[Pp]arameters?|[Ss]tale|[Dd]emo lane|[Oo]fficial documentation)\b",
}


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def site_files():
    out = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                         cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return sorted(f for f in set(out.split("\0")) if f and os.path.isfile(os.path.join(ROOT, f)))


def slug(heading):
    """A heading's anchor, as the site generator makes it."""
    words = re.sub(r"<[^>]+>|[*`]|\]\([^)]*\)|\[", "", heading).strip().lower()
    return re.sub(r"[^\w\- ]", "", words).replace(" ", "-")


def anchors(path):
    text = read(path)
    prose = re.sub(r"```.*?```", "", text, flags=re.S)
    found = [slug(h) for h in re.findall(r"^#{1,6} (.+)$", prose, re.M)] if path.endswith(".md") else []
    return found + re.findall(r'\bid="([^"]+)"', text)


def source_of(url):
    """The file behind a site address: /docs/tables.html comes from docs/tables.md."""
    path = url.lstrip("/")
    if path.endswith("/") or not path:
        path += "index.html"
    for candidate in (path, re.sub(r"\.html$", ".md", path)):
        if os.path.isfile(os.path.join(ROOT, candidate)):
            return candidate
    return None


def links(path, text):
    prose = re.sub(r"```.*?```|`[^`\n]*`", "", text, flags=re.S)
    yield from re.findall(r"\]\(([^)\s]+)\)", prose)
    yield from re.findall(r'(?:href|src|poster|data-src)="([^"{]+)"', prose)
    yield from re.findall(r'"(/[^"]*)" \| relative_url', prose)


def main():
    problems, files = [], site_files()
    pages = [f for f in files if f.endswith((".md", ".html")) and not f.startswith("tools/")]

    for path in pages:
        text = read(path)
        for link in links(path, text):
            if re.match(r"(?:https?:|mailto:)", link):
                continue
            target, _, anchor = link.partition("#")
            if not target:
                found = path
            elif target.startswith("/"):
                found = source_of(target) if not target.startswith("//") else None
            else:
                found = source_of(os.path.normpath(os.path.join(os.path.dirname(path), target))
                                  + ("/" if target.endswith("/") else ""))
            if path.startswith("_"):            # an include's own anchors live on the page that uses it
                anchor = ""
            if not found:
                problems.append("%s: %s leads nowhere" % (path, link))
            elif anchor and anchor not in anchors(found):
                problems.append("%s: %s has no such section" % (path, link))
        for image in re.findall(r"!\[([^\]]*)\]", text):
            if len(image) < 15:
                problems.append("%s: an image needs alt text that says what it shows" % path)
        if path != "README.md":
            for what, pattern in PRIVATE.items():
                for hit in re.findall(pattern, text):
                    problems.append("%s: %s: %s" % (path, what, hit))
        if path.startswith("docs/") and len(re.findall(r"^# ", re.sub(r"```.*?```", "", text, flags=re.S), re.M)) != 1:
            problems.append("%s: a page has one title" % path)

    listed = {source_of(p["url"]) for group in json.loads(read("_data/docs.json")) for p in group["pages"]}
    for path in (f for f in pages if f.startswith("docs/")):
        if path not in listed:
            problems.append("%s: not in _data/docs.json" % path)
    for path in (f for f in pages if f.startswith("moved/")):
        to, _, anchor = re.search(r'^to: "(.+)"', read(path), re.M).group(1).partition("#")
        found = source_of(to)
        if not found or (anchor and anchor not in anchors(found)):
            problems.append("%s: leads to a page or section that is not there" % path)

    manifest = json.loads(read("_data/features.json"))
    for feature in manifest["features"]:
        page, _, anchor = feature["docs"].partition("#")
        if feature["status"] not in STATUSES:
            problems.append("features.json: %s has the label %s" % (feature["id"], feature["status"]))
        if page not in files or (anchor and anchor not in anchors(page)):
            problems.append("features.json: %s leads nowhere" % feature["id"])

    lower = {}
    for path in files:
        if os.path.getsize(os.path.join(ROOT, path)) >= MAX_BYTES:
            problems.append("%s: 100 MB or more" % path)
        if lower.setdefault(path.lower(), path) != path:
            problems.append("%s and %s differ only in case" % (path, lower[path.lower()]))

    print("\n".join(problems) or "%d pages checked, no problems" % len(pages))
    sys.exit(bool(problems))


if __name__ == "__main__":
    main()
