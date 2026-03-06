#!/usr/bin/env python3
"""
Fetch GeeksForGeeks curated interview question lists and save them
as checklist markdown files in the relevant topic folders.

Usage:
    python gfg_fetcher.py --topic arrays
    python gfg_fetcher.py --topic dp
    python gfg_fetcher.py --topic strings
    python gfg_fetcher.py --list-topics
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import requests
from bs4 import BeautifulSoup

GFG_TOPICS = {
    "arrays": {
        "url": "https://www.geeksforgeeks.org/top-50-array-coding-problems-for-interviews/",
        "title": "Top Array Problems",
        "folder": "arrays_and_hashing",
    },
    "strings": {
        "url": "https://www.geeksforgeeks.org/top-50-string-coding-problems-for-interviews/",
        "title": "Top String Problems",
        "folder": "arrays_and_hashing",
    },
    "linked-list": {
        "url": "https://www.geeksforgeeks.org/top-20-linked-list-interview-question/",
        "title": "Top Linked List Problems",
        "folder": "linked_list",
    },
    "stack-queue": {
        "url": "https://www.geeksforgeeks.org/top-50-problems-on-stack-data-structure-asked-in-interviews/",
        "title": "Top Stack & Queue Problems",
        "folder": "stack",
    },
    "trees": {
        "url": "https://www.geeksforgeeks.org/top-50-tree-coding-problems-for-interviews/",
        "title": "Top Tree Problems",
        "folder": "trees",
    },
    "graphs": {
        "url": "https://www.geeksforgeeks.org/top-50-graph-coding-problems-for-interviews/",
        "title": "Top Graph Problems",
        "folder": "graphs",
    },
    "dp": {
        "url": "https://www.geeksforgeeks.org/top-50-dynamic-programming-coding-problems-for-interviews/",
        "title": "Top Dynamic Programming Problems",
        "folder": "dynamic_programming",
    },
    "greedy": {
        "url": "https://www.geeksforgeeks.org/top-20-greedy-algorithms-interview-questions/",
        "title": "Top Greedy Problems",
        "folder": "greedy",
    },
    "backtracking": {
        "url": "https://www.geeksforgeeks.org/top-20-backtracking-algorithm-interview-questions/",
        "title": "Top Backtracking Problems",
        "folder": "backtracking",
    },
    "bit-manipulation": {
        "url": "https://www.geeksforgeeks.org/top-interview-problems-on-bit-manipulation/",
        "title": "Top Bit Manipulation Problems",
        "folder": "bit_manipulation",
    },
}

LEETCODE_ROOT = Path(__file__).resolve().parent.parent / "leetcode"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (interview-prep-fetcher)",
}


def scrape_problem_list(url: str) -> list[dict]:
    resp = requests.get(url, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    problems = []
    for link in soup.select("article a, .entry-content a, .text a"):
        href = link.get("href", "")
        text = link.get_text(strip=True)
        if (
            text
            and href
            and "geeksforgeeks.org" in href
            and len(text) > 5
            and not text.lower().startswith("http")
            and "login" not in href
            and "practice" not in href.split("/")[-1:]
        ):
            if text not in [p["title"] for p in problems]:
                problems.append({"title": text, "url": href})

    return problems


def save_checklist(topic_key: str, problems: list[dict]) -> Path:
    topic = GFG_TOPICS[topic_key]
    folder = LEETCODE_ROOT / topic["folder"]
    folder.mkdir(parents=True, exist_ok=True)
    filepath = folder / f"gfg_{topic_key}_checklist.md"

    lines = [f"# {topic['title']} (GeeksForGeeks)\n"]
    lines.append(f"Source: {topic['url']}\n")
    lines.append(f"Total: {len(problems)} problems\n\n")

    for i, p in enumerate(problems, 1):
        lines.append(f"- [ ] [{p['title']}]({p['url']})\n")

    filepath.write_text("".join(lines))
    return filepath


def main():
    parser = argparse.ArgumentParser(
        description="Fetch GeeksForGeeks curated problem lists."
    )
    parser.add_argument(
        "--topic",
        choices=list(GFG_TOPICS.keys()),
        help="Topic to fetch",
    )
    parser.add_argument(
        "--list-topics",
        action="store_true",
        help="Show all available topics",
    )
    args = parser.parse_args()

    if args.list_topics or not args.topic:
        print("Available topics:\n")
        for key, info in GFG_TOPICS.items():
            print(f"  {key:20s} -> {info['title']}")
        print(f"\nUsage: python {Path(__file__).name} --topic <topic>")
        return

    topic = GFG_TOPICS[args.topic]
    print(f"Fetching {topic['title']} from GeeksForGeeks ...")
    problems = scrape_problem_list(topic["url"])

    if not problems:
        print("No problems found. The page structure may have changed.", file=sys.stderr)
        sys.exit(1)

    print(f"Found {len(problems)} problem(s).")
    filepath = save_checklist(args.topic, problems)
    print(f"Saved checklist to: {filepath}")


if __name__ == "__main__":
    main()
