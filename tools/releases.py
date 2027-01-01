#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Perpimons
"""Compare archived Perpimons releases or verify the latest public browser files."""

import argparse
import hashlib
import json
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from http.client import HTTPException, HTTPSConnection
from pathlib import Path

PROFILE = Path(__file__).resolve().parents[1] / "profile"
RELEASE = re.compile(r"(practice|desk)-([0-9]{4}-[0-9]{2}-[0-9]{2})(?:-r([1-9][0-9]*)([a-z]?))?\.json")
ASSET = re.compile(r"(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_-]+(?:\.[A-Za-z0-9_-]+)+")
ROUTES = {"index.html": "/", "game.html": "/game", "pilots.html": "/pilots", "battle.html": "/battle",
          "terms.html": "/terms", "privacy.html": "/privacy",
          "docs.html": "/docs", "percolator.html": "/docs/percolator"}
VERSIONED_ART = re.compile(
    r"landing-art/(?:(?:cosmic-trailer|hatchery-playthrough|phoenix-city)\.mp4|social-card\.png|"
    r"(?:(?:loft|belvedere|atelier)(?:-night)?|reef|"
    r"(?:decor|view|preview|postcard|rock-egg|practice-recap|yard|frontier|rock-city)-[a-z0-9-]+)\.webp)"
)


def archive():
    if PROFILE.is_symlink() or not PROFILE.is_dir():
        raise ValueError("Missing or linked profile directory")
    entries = []
    for path in PROFILE.glob("*.json"):
        match = RELEASE.fullmatch(path.name)
        if not match:
            continue
        if path.is_symlink() or not path.is_file():
            raise ValueError("Expected a regular release file")
        kind, day, revision, suffix = match.groups()
        entries.append((date.fromisoformat(day), int(revision or 1), suffix or "", kind == "desk", path.name))
    return [entry[-1] for entry in sorted(entries)]


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate manifest key")
    return result


def files(raw):
    record = json.loads(raw, object_pairs_hook=unique)
    if not isinstance(record, dict) or record.get("algorithm") != "SHA-256":
        raise ValueError("Expected a SHA-256 manifest")
    entries = record.get("files")
    if not isinstance(entries, dict) or not entries:
        raise ValueError("Missing file list")
    for name, digest in entries.items():
        if not ASSET.fullmatch(name) or name.startswith("api/"):
            raise ValueError("Invalid browser file path")
        if not isinstance(digest, str) or not re.fullmatch("[0-9a-f]{64}", digest):
            raise ValueError("Invalid SHA-256 digest")
    return entries


def compare(before, after):
    old, new = (files((PROFILE / name).read_bytes()) for name in (before, after))
    changed = {name for name in new.keys() & old.keys() if new[name] != old[name]}
    print(f"{before} -> {after}")
    for title, names in (("Added", new.keys() - old.keys()),
                         ("Modified", changed), ("Removed", old.keys() - new.keys())):
        print(f"{title} ({len(names)})")
        for name in sorted(names):
            print(f"  {name}")


def art_paths(html, names):
    # The room and city galleries, films and link previews share the title artwork version.
    tags = re.findall(r'\b(?:src|href)=["\'](room-activities\.js|landing-art/view-starfall\.webp)'
                      r'([^"\']*)["\']', html)
    queries = {query for _, query in tags}
    if not queries or queries == {""}:
        return {}
    if len({name for name, _ in tags}) != 2 or len(queries) != 1:
        raise ValueError("Inconsistent room artwork versions in game.html")
    query = queries.pop()
    if not re.fullmatch(r"\?v=[A-Za-z0-9_-]{1,64}", query):
        raise ValueError("Invalid room artwork version in game.html")
    return {name: name + query for name in names if VERSIONED_ART.fullmatch(name)}


def check(name, expected):
    connection = HTTPSConnection("perpimons.com", timeout=15)
    try:
        connection.request("GET", ROUTES.get(name, "/" + name), headers={
            "User-Agent": "Perpimons-Public-Release-Check/1.0 (+https://perpimons.com/)",
            "Accept-Encoding": "identity",
        })
        response = connection.getresponse()
        if response.status != 200:
            raise ValueError(f"{name} returned HTTP {response.status}")
        digest = hashlib.sha256()
        page = bytearray()
        while chunk := response.read(65536):
            digest.update(chunk)
            if name == "game.html":
                page.extend(chunk)
        if digest.hexdigest() != expected:
            raise ValueError(f"{name} SHA-256 mismatch, expected {expected}, got {digest.hexdigest()}")
        if name == "game.html":
            return page.decode()
    except (HTTPException, OSError) as exc:
        raise ValueError(f"Cannot fetch {name} ({type(exc).__name__})") from exc
    finally:
        connection.close()


def verify(latest):
    raw = (PROFILE / latest).read_bytes()
    entries = files(raw)
    check("release.json", hashlib.sha256(raw).hexdigest())
    page = check("game.html", entries["game.html"]) if "game.html" in entries else ""
    art = art_paths(page, entries)
    paths = {art.get(name, name): digest for name, digest in entries.items() if name != "game.html"}
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(check, paths, paths.values()))
    print(f"Verified {latest} and {len(entries)} public files on perpimons.com")


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("names", metavar="MANIFEST", nargs="*",
                        help="two profile basenames in comparison order (default: latest pair)")
    parser.add_argument("--live", action="store_true", help="verify the latest archive against perpimons.com")
    args = parser.parse_args()
    try:
        names = archive()
        if args.live:
            if args.names:
                parser.error("--live always uses the latest archive and takes no filenames")
            if not names:
                raise ValueError("No archived releases")
            verify(names[-1])
        else:
            pair = args.names or names[-2:]
            if len(pair) != 2 or any(name not in names for name in pair):
                raise ValueError("Choose two archived manifest basenames from profile")
            compare(*pair)
    except OSError as exc:
        parser.exit(1, f"Cannot read the release archive ({type(exc).__name__})\n")
    except ValueError as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
