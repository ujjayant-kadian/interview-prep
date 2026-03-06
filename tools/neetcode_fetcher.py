#!/usr/bin/env python3
"""
Batch-fetch NeetCode 150 or Blind 75 problems and create solution files.

Downloads NeetCode's curated problem list, filters by list/difficulty/topic,
then uses leetcode_fetcher to create each solution file.

Usage:
    python neetcode_fetcher.py --list neetcode150
    python neetcode_fetcher.py --list blind75 --difficulty easy
    python neetcode_fetcher.py --list neetcode150 --topic "Arrays & Hashing"
    python neetcode_fetcher.py --list blind75 --dry-run
    python neetcode_fetcher.py --list neetcode150 --lang java
"""

from __future__ import annotations

import argparse
import json
import sys
import time

import requests

from leetcode_fetcher import create_solution_file, fetch_problem_by_slug

NEETCODE_DATA_URL = (
    "https://raw.githubusercontent.com/neetcode-gh/leetcode/main/.problemSiteData.json"
)


def download_problem_list() -> list[dict]:
    print("Downloading NeetCode problem data ...")
    resp = requests.get(NEETCODE_DATA_URL, timeout=15)
    resp.raise_for_status()
    return resp.json()


def filter_problems(
    problems: list[dict],
    list_name: str,
    difficulty: str | None = None,
    topic: str | None = None,
) -> list[dict]:
    filtered = []
    for p in problems:
        if list_name == "neetcode150" and not p.get("neetcode150"):
            continue
        if list_name == "blind75" and not p.get("blind75"):
            continue
        if difficulty and p.get("difficulty", "").lower() != difficulty.lower():
            continue
        if topic and p.get("pattern", "").lower() != topic.lower():
            continue
        filtered.append(p)
    return filtered


def extract_slug(link: str) -> str:
    return link.strip("/").split("/")[-1] if "/" in link else link.strip("/")


def main():
    parser = argparse.ArgumentParser(
        description="Batch-fetch NeetCode curated problems."
    )
    parser.add_argument(
        "--list",
        required=True,
        choices=["neetcode150", "blind75"],
        help="Which curated list to fetch",
    )
    parser.add_argument(
        "--difficulty",
        choices=["easy", "medium", "hard"],
        help="Filter by difficulty",
    )
    parser.add_argument("--topic", help='Filter by topic (e.g., "Arrays & Hashing")')
    parser.add_argument(
        "--lang",
        choices=["python", "java"],
        default="python",
        help="Language for solution files (default: python)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview which files would be created without creating them",
    )
    args = parser.parse_args()

    all_problems = download_problem_list()
    problems = filter_problems(all_problems, args.list, args.difficulty, args.topic)

    if not problems:
        print("No problems matched the given filters.")
        sys.exit(0)

    print(f"\nFound {len(problems)} problem(s) matching filters:\n")
    for i, p in enumerate(problems, 1):
        slug = extract_slug(p.get("link", ""))
        print(f"  {i:3d}. [{p['difficulty']:6s}] {p['problem']}  ({p.get('pattern', '?')})")

    if args.dry_run:
        print("\n[Dry run] No files created.")
        return

    print(f"\nFetching and creating {len(problems)} solution file(s) ...\n")
    created = 0
    errors = 0

    for p in problems:
        slug = extract_slug(p.get("link", ""))
        try:
            question = fetch_problem_by_slug(slug)
            create_solution_file(question, args.lang)
            created += 1
            time.sleep(0.5)
        except Exception as e:
            print(f"  [ERROR] {p['problem']}: {e}", file=sys.stderr)
            errors += 1

    print(f"\nDone. Created: {created}, Errors: {errors}")


if __name__ == "__main__":
    main()
