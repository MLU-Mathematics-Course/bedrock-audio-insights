#!/usr/bin/env python3
"""Create GitHub issues from github-project-tickets.csv using the gh CLI.

Usage:
  python import_tickets.py OWNER/REPO [--project PROJECT_NUMBER] [--csv FILE] [--dry-run]

Prereqs:
  gh auth login
  gh auth refresh -s project      # only needed if using --project

Pass 1 creates every issue. Pass 2 rewrites each body so dependencies read
"Depends on #12, #13" using real issue numbers instead of T-ids.
"""
import argparse
import csv
import re
import subprocess
import sys


def gh(*args, dry=False):
    if dry:
        print("DRY RUN: gh", *args)
        return ""
    res = subprocess.run(["gh", *args], capture_output=True, text=True)
    if res.returncode != 0:
        sys.exit(f"gh {' '.join(args[:3])} failed: {res.stderr.strip()}")
    return res.stdout.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo", help="OWNER/REPO")
    ap.add_argument("--project", help="GitHub Project (v2) number to add issues to")
    ap.add_argument("--csv", default="github-project-tickets.csv")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    owner = a.repo.split("/")[0]

    with open(a.csv, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    # Ensure labels exist (idempotent with --force)
    labels = {l.strip() for r in rows for l in r["Labels"].split(",") if l.strip()}
    for label in sorted(labels):
        gh("label", "create", label, "--repo", a.repo, "--force", dry=a.dry_run)

    # Pass 1: create issues
    created = {}  # T-id -> (issue number, url)
    for r in rows:
        tid = r["Title"].split(" - ")[0].strip()
        deps = r["Dependencies"].strip()
        body = r["Body"] + (f"\n\nDepends on: {deps}" if deps else "")
        url = gh("issue", "create", "--repo", a.repo, "--title", r["Title"],
                 "--body", body, "--label", r["Labels"], dry=a.dry_run)
        num = int(url.rstrip("/").split("/")[-1]) if url else 0
        created[tid] = (num, url)
        print(f"{tid} -> #{num}")
        if a.project:
            gh("project", "item-add", a.project, "--owner", owner,
               "--url", url, dry=a.dry_run)

    # Pass 2: swap T-ids in the dependency line for issue numbers
    if not a.dry_run:
        for r in rows:
            deps = [d.strip() for d in r["Dependencies"].split(",") if d.strip()]
            if not deps:
                continue
            tid = r["Title"].split(" - ")[0].strip()
            refs = ", ".join(f"#{created[d][0]}" for d in deps if d in created)
            body = re.sub(r"\n\nDepends on: .*$", "", r["Body"]) + f"\n\nDepends on: {refs}"
            gh("issue", "edit", str(created[tid][0]), "--repo", a.repo, "--body", body)

    print(f"Done: {len(created)} issues.")


if __name__ == "__main__":
    main()
