#!/usr/bin/env python3
"""Builds changelog.json from the release files, and writes a release's notes as Markdown.

  tools/build_feed.py            write changelog.json from releases/*.json
  tools/build_feed.py --check    fail if changelog.json is not what the release files give
  tools/build_feed.py --list     print "id<TAB>title<TAB>beta|release" for every release
  tools/build_feed.py --notes ID print that release's notes as Markdown

Each file in releases/ is one release, named <id>.json. changelog.json is what the app and
hopgrid.app read; it is never edited by hand.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCHEMA = 1
KINDS = {"new": "New", "improved": "Improved", "fixed": "Fixed"}


def load():
    releases = []
    for path in sorted((ROOT / "releases").glob("*.json")):
        release = json.loads(path.read_text(encoding="utf-8"))
        problems = []
        if release.get("id") != path.stem:
            problems.append('"id" must equal the file name')
        if not re.fullmatch(r"[A-Za-z0-9._-]{1,60}", path.stem):
            problems.append("the name may hold letters, digits, '.', '_' and '-' only, 60 at most")
        if not isinstance(release.get("version"), str):
            problems.append('"version" is missing')
        if not isinstance(release.get("build"), int) or release["build"] < 1:
            problems.append('"build" must be a number, 1 or more')
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(release.get("date", ""))):
            problems.append('"date" must be YYYY-MM-DD')
        if release.get("channel") not in ("beta", "release"):
            problems.append('"channel" must be "beta" or "release"')
        if not release.get("sections") and not release.get("headline"):
            problems.append("needs a headline or sections")
        for section in release.get("sections", []):
            if section.get("kind") not in KINDS:
                problems.append(f'section kind "{section.get("kind")}" is not new, improved or fixed')
        if problems:
            sys.exit(f"{path.name}: " + "; ".join(problems))
        releases.append(release)
    # Newest first, as the app sorts them: date, then build, then id.
    releases.sort(key=lambda r: (r["date"], r["build"], r["id"]), reverse=True)
    return releases


def feed_text(releases):
    return json.dumps({"schema": SCHEMA, "releases": releases}, ensure_ascii=False, indent=2) + "\n"


def title(release):
    return f'Version {release["version"]} (build {release["build"]})'


def notes(release):
    lines = []
    if release.get("headline"):
        lines += [release["headline"], ""]
    for section in release.get("sections", []):
        lines += [f'## {KINDS[section["kind"]]}', ""]
        for item in section.get("items", []):
            text = item["text"]
            lines.append(f'- **{item["title"]}.** {text}' if item.get("title") else f"- {text}")
        lines.append("")
    if release.get("testing"):
        lines += ["## What to test", ""] + [f"- {line}" for line in release["testing"]] + [""]
    lines.append("Read every release at https://hopgrid.app/changelog/")
    return "\n".join(lines) + "\n"


def main():
    releases = load()
    args = sys.argv[1:]
    target = ROOT / "changelog.json"
    if args[:1] == ["--check"]:
        if not target.exists() or target.read_text(encoding="utf-8") != feed_text(releases):
            sys.exit("changelog.json is out of date: run tools/build_feed.py")
    elif args[:1] == ["--list"]:
        for release in releases:
            print(f'{release["id"]}\t{title(release)}\t{release["channel"]}')
    elif args[:1] == ["--notes"]:
        matches = [r for r in releases if r["id"] == args[1]]
        if not matches:
            sys.exit(f"no release {args[1]}")
        sys.stdout.write(notes(matches[0]))
    else:
        target.write_text(feed_text(releases), encoding="utf-8")
        print(f"changelog.json: {len(releases)} releases")


if __name__ == "__main__":
    main()
