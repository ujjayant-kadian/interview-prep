#!/usr/bin/env python3
"""
Fetch LeetCode problems and create solution files in the appropriate topic folders.

Single problem:
    python leetcode_fetcher.py two-sum
    python leetcode_fetcher.py 1
    python leetcode_fetcher.py 1 --lang java

Batch by topic and difficulty:
    python leetcode_fetcher.py --topic array --difficulty hard --limit 50
    python leetcode_fetcher.py --topic dynamic-programming --difficulty medium --limit 20
    python leetcode_fetcher.py --topic tree --difficulty easy --dry-run
    python leetcode_fetcher.py --list-topics
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import textwrap
import time
from pathlib import Path

import requests

GRAPHQL_URL = "https://leetcode.com/graphql"

HEADERS = {
    "Content-Type": "application/json",
    "User-Agent": "Mozilla/5.0 (interview-prep-fetcher)",
}

TOPIC_FOLDER_MAP = {
    "array": "arrays_and_hashing",
    "hash table": "arrays_and_hashing",
    "string": "arrays_and_hashing",
    "two pointers": "two_pointers",
    "sliding window": "sliding_window",
    "stack": "stack",
    "monotonic stack": "stack",
    "binary search": "binary_search",
    "linked list": "linked_list",
    "tree": "trees",
    "binary tree": "trees",
    "binary search tree": "trees",
    "trie": "tries",
    "heap (priority queue)": "heap_priority_queue",
    "backtracking": "backtracking",
    "graph": "graphs",
    "breadth-first search": "graphs",
    "depth-first search": "graphs",
    "topological sort": "graphs",
    "union find": "graphs",
    "dynamic programming": "dynamic_programming",
    "greedy": "greedy",
    "sorting": "arrays_and_hashing",
    "bit manipulation": "bit_manipulation",
    "math": "math_and_geometry",
    "geometry": "math_and_geometry",
    "matrix": "math_and_geometry",
    "interval": "intervals",
}

LEETCODE_ROOT = Path(__file__).resolve().parent.parent / "leetcode"


def fetch_problem_by_slug(slug: str) -> dict:
    query = """
    query getQuestionDetail($titleSlug: String!) {
        question(titleSlug: $titleSlug) {
            questionId
            questionFrontendId
            title
            titleSlug
            difficulty
            content
            topicTags { name slug }
            hints
        }
    }
    """
    resp = requests.post(
        GRAPHQL_URL,
        json={"query": query, "variables": {"titleSlug": slug}},
        headers=HEADERS,
        timeout=15,
    )
    resp.raise_for_status()
    data = resp.json()
    question = data.get("data", {}).get("question")
    if not question:
        raise ValueError(f"Problem '{slug}' not found on LeetCode.")
    return question


def fetch_slug_by_number(number: int) -> str:
    query = """
    query problemsetQuestionList($categorySlug: String, $limit: Int, $skip: Int, $filters: QuestionListFilterInput) {
        problemsetQuestionList: questionList(categorySlug: $categorySlug, limit: $limit, skip: $skip, filters: $filters) {
            questions: data { frontendQuestionId: questionFrontendId titleSlug }
        }
    }
    """
    resp = requests.post(
        GRAPHQL_URL,
        json={
            "query": query,
            "variables": {
                "categorySlug": "",
                "skip": 0,
                "limit": 1,
                "filters": {"searchKeywords": str(number)},
            },
        },
        headers=HEADERS,
        timeout=15,
    )
    resp.raise_for_status()
    questions = (
        resp.json()
        .get("data", {})
        .get("problemsetQuestionList", {})
        .get("questions", [])
    )
    for q in questions:
        if str(q.get("frontendQuestionId")) == str(number):
            return q["titleSlug"]

    print(f"Error: Problem #{number} not found on LeetCode.", file=sys.stderr)
    sys.exit(1)


def strip_html(text: str) -> str:
    text = html.unescape(text)
    text = re.sub(r"<code>", "`", text)
    text = re.sub(r"</code>", "`", text)
    text = re.sub(r"<strong[^>]*>", "", text)
    text = re.sub(r"</strong>", "", text)
    text = re.sub(r"<em>", "", text)
    text = re.sub(r"</em>", "", text)
    text = re.sub(r"</?p>", "\n", text)
    text = re.sub(r"<br\s*/?>", "\n", text)
    text = re.sub(r"</?ul>", "\n", text)
    text = re.sub(r"<li>", "  - ", text)
    text = re.sub(r"</li>", "\n", text)
    text = re.sub(r"<pre>", "\n", text)
    text = re.sub(r"</pre>", "\n", text)
    text = re.sub(r"</?sup>", "", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


GENERIC_TAGS = {"array", "hash table", "string", "sorting", "math", "matrix"}


def pick_topic_folder(topic_tags: list[dict]) -> str:
    specific = None
    generic = None
    for tag in topic_tags:
        folder = TOPIC_FOLDER_MAP.get(tag["name"].lower())
        if folder and tag["name"].lower() not in GENERIC_TAGS:
            if not specific:
                specific = folder
        elif folder and not generic:
            generic = folder
    return specific or generic or "arrays_and_hashing"


def slugify(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", title.lower()).strip("_")


def generate_python_file(question: dict) -> str:
    qid = question["questionFrontendId"]
    title = question["title"]
    difficulty = question["difficulty"]
    slug = question["titleSlug"]
    description = strip_html(question.get("content") or "No description available.")

    indented_desc = "\n".join(f"    {line}" for line in description.splitlines())

    return f'''"""
Problem: {qid}. {title}
Difficulty: {difficulty}
Link: https://leetcode.com/problems/{slug}/

Description:
{indented_desc}

Approach:
    TODO: Describe your approach here.

Time Complexity: O(?)
Space Complexity: O(?)
"""


class Solution:
    pass  # TODO: implement
'''


def generate_java_file(question: dict) -> str:
    qid = question["questionFrontendId"]
    title = question["title"]
    difficulty = question["difficulty"]
    slug = question["titleSlug"]
    description = strip_html(question.get("content") or "No description available.")

    indented_desc = "\n".join(f" * {line}" for line in description.splitlines())
    class_name = re.sub(r"[^A-Za-z0-9]", "", title)

    return f"""/**
 * Problem: {qid}. {title}
 * Difficulty: {difficulty}
 * Link: https://leetcode.com/problems/{slug}/
 *
 * Description:
{indented_desc}
 *
 * Approach:
 *     TODO: Describe your approach here.
 *
 * Time Complexity: O(?)
 * Space Complexity: O(?)
 */
public class {class_name} {{
    // TODO: implement
}}
"""


def create_solution_file(question: dict, lang: str) -> Path:
    topic_folder = pick_topic_folder(question.get("topicTags", []))
    difficulty = question["difficulty"].lower()
    name = slugify(question["title"])
    folder = LEETCODE_ROOT / topic_folder
    folder.mkdir(parents=True, exist_ok=True)

    if lang == "java":
        filename = f"{name}_{difficulty}.java"
        content = generate_java_file(question)
    else:
        filename = f"{name}_{difficulty}.py"
        content = generate_python_file(question)

    filepath = folder / filename
    if filepath.exists():
        print(f"  Skipped (exists): {filepath}")
        return None

    filepath.write_text(content)
    print(f"  Created: {filepath}")
    return filepath


def resolve_slug(problem_input: str) -> str:
    if problem_input.isdigit():
        return fetch_slug_by_number(int(problem_input))
    return problem_input.strip().lower().replace(" ", "-")


# ---------------------------------------------------------------------------
# Batch mode: fetch problems by topic + difficulty from LeetCode's full DB
# ---------------------------------------------------------------------------

BATCH_QUERY = """
query problemsetQuestionList(
    $categorySlug: String, $limit: Int, $skip: Int,
    $filters: QuestionListFilterInput
) {
    problemsetQuestionList: questionList(
        categorySlug: $categorySlug, limit: $limit,
        skip: $skip, filters: $filters
    ) {
        total: totalNum
        questions: data {
            frontendQuestionId: questionFrontendId
            title
            titleSlug
            difficulty
            topicTags { name slug }
        }
    }
}
"""

TOPIC_TAGS_QUERY = """
query {
    topicTags {
        name
        slug
    }
}
"""


def fetch_topic_list() -> list[dict]:
    resp = requests.post(
        GRAPHQL_URL,
        json={"query": TOPIC_TAGS_QUERY},
        headers=HEADERS,
        timeout=15,
    )
    resp.raise_for_status()
    return resp.json().get("data", {}).get("topicTags", [])


def fetch_problems_by_filter(
    tag_slug: str | None = None,
    difficulty: str | None = None,
    limit: int = 50,
) -> tuple[int, list[dict]]:
    filters: dict = {}
    if tag_slug:
        filters["tags"] = [tag_slug]
    if difficulty:
        filters["difficulty"] = difficulty.upper()

    resp = requests.post(
        GRAPHQL_URL,
        json={
            "query": BATCH_QUERY,
            "variables": {
                "categorySlug": "",
                "skip": 0,
                "limit": limit,
                "filters": filters,
            },
        },
        headers=HEADERS,
        timeout=30,
    )
    resp.raise_for_status()
    data = resp.json().get("data", {}).get("problemsetQuestionList", {})
    return data.get("total", 0), data.get("questions", [])


def run_batch(tag_slug: str, difficulty: str | None, limit: int, lang: str, dry_run: bool):
    print(f"Querying LeetCode: topic={tag_slug}, difficulty={difficulty or 'any'}, limit={limit} ...")
    total, questions = fetch_problems_by_filter(tag_slug, difficulty, limit)
    print(f"Found {total} total matches on LeetCode, fetched top {len(questions)}.\n")

    if not questions:
        print("No problems found for the given filters.")
        return

    for i, q in enumerate(questions, 1):
        print(f"  {i:3d}. [{q['difficulty']:6s}] {q['frontendQuestionId']:>4s}. {q['title']}")

    if dry_run:
        print(f"\n[Dry run] No files created. Use without --dry-run to create {len(questions)} file(s).")
        return

    print(f"\nCreating {len(questions)} solution file(s) ...\n")
    created, skipped, errors = 0, 0, 0

    for q in questions:
        try:
            detail = fetch_problem_by_slug(q["titleSlug"])
            result = create_solution_file(detail, lang)
            if result is None:
                skipped += 1
            else:
                created += 1
            time.sleep(0.3)
        except Exception as e:
            print(f"  [ERROR] {q['title']}: {e}", file=sys.stderr)
            errors += 1

    print(f"\nDone. Created: {created}, Skipped (dedup): {skipped}, Errors: {errors}")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="Fetch LeetCode problems and create solution files.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
            single problem:
              python leetcode_fetcher.py two-sum
              python leetcode_fetcher.py 1 --lang java

            batch by topic:
              python leetcode_fetcher.py --topic array --difficulty hard --limit 50
              python leetcode_fetcher.py --topic dynamic-programming --difficulty medium
              python leetcode_fetcher.py --list-topics
        """),
    )

    parser.add_argument(
        "problem",
        nargs="?",
        default=None,
        help="Problem slug (e.g., 'two-sum') or number (e.g., '1')",
    )
    parser.add_argument(
        "--lang",
        choices=["python", "java"],
        default="python",
        help="Language for solution files (default: python)",
    )
    parser.add_argument(
        "--topic",
        help="LeetCode tag slug for batch mode (e.g., 'array', 'dynamic-programming', 'tree')",
    )
    parser.add_argument(
        "--difficulty",
        choices=["easy", "medium", "hard"],
        help="Filter by difficulty (batch mode)",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=50,
        help="Max number of problems to fetch in batch mode (default: 50)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview which files would be created without creating them",
    )
    parser.add_argument(
        "--list-topics",
        action="store_true",
        help="List all available LeetCode topic tags and exit",
    )
    args = parser.parse_args()

    if args.list_topics:
        topics = fetch_topic_list()
        print(f"Available LeetCode topic tags ({len(topics)}):\n")
        for t in sorted(topics, key=lambda x: x["slug"]):
            print(f"  {t['slug']:40s}  {t['name']}")
        return

    if args.topic:
        run_batch(args.topic, args.difficulty, args.limit, args.lang, args.dry_run)
        return

    if not args.problem:
        parser.print_help()
        sys.exit(1)

    slug = resolve_slug(args.problem)
    print(f"Fetching problem: {slug} ...")
    try:
        question = fetch_problem_by_slug(slug)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    print(f"  -> {question['questionFrontendId']}. {question['title']} ({question['difficulty']})")
    create_solution_file(question, args.lang)


if __name__ == "__main__":
    main()
