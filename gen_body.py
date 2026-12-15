#!/usr/bin/env python3
"""Update only the inline version links. All profile copy lives in README.md."""
import argparse
import json
import re
import subprocess
from pathlib import Path

README = Path(__file__).resolve().with_name("README.md")
PROJECTS = ("OpenEdu", "Keys", "RADAR", "TerraPlayer", "sidemic")
VERSION = r"v[0-9]+\.[0-9]+\.[0-9]+"


def published_versions():
    # One read, limited to these public originals. Never embed release notes.
    fields = [
        f'{name}: repository(owner:"TerraByte-Dev", name:"{name}") {{'
        ' isPrivate isFork latestRelease { tagName isDraft isPrerelease } }'
        for name in PROJECTS
    ]
    raw = subprocess.check_output(
        ["gh", "api", "graphql", "-f", "query=query { " + " ".join(fields) + " }"],
        timeout=30,
    )
    data = json.loads(raw)["data"]
    versions = {}
    for name in PROJECTS:
        repo = data[name]
        if not repo or repo["isPrivate"] or repo["isFork"]:
            raise ValueError(f"{name} is not a public original")
        release = repo["latestRelease"]
        if not release or release["isDraft"] or release["isPrerelease"]:
            raise ValueError(f"{name} has no stable release")
        versions[name] = release["tagName"]
    return versions


def render(text, versions):
    for name in PROJECTS:
        prefix = f"https://github.com/TerraByte-Dev/{name}/releases/tag/"
        # Match a single Markdown link whose label agrees with its target.
        pattern = rf"\[`({VERSION})`\]\({re.escape(prefix)}\1\)"
        if len(re.findall(pattern, text)) != 1:
            raise ValueError(f"Expected one matching version link for {name}")
        if versions is not None:
            tag = versions[name]
            if not re.fullmatch(VERSION, tag):
                raise ValueError(f"Unexpected release tag for {name}")
            text = re.sub(pattern, f"[`{tag}`]({prefix}{tag})", text)
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="validate local links offline")
    args = parser.parse_args()
    original = README.read_bytes()
    versions = None if args.check else published_versions()
    # Validate the entire set before writing. Preserve line endings and hand edits.
    updated = render(original.decode("utf-8"), versions).encode("utf-8")
    if original != updated:
        README.write_bytes(updated)
        print("Updated release links.")
    else:
        print("No changes to release links.")


if __name__ == "__main__":
    main()
