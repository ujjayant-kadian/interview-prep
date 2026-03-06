#!/usr/bin/env python3
"""
Fetch a LeetCode problem by slug or number and create a solution file
in the appropriate topic folder.

Usage:
    python leetcode_fetcher.py two-sum
    python leetcode_fetcher.py 1
    python leetcode_fetcher.py 1 --lang java
"""

import argparse
import html
import json
import re
import sys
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
        print(f"Error: Problem '{slug}' not found on LeetCode.", file=sys.stderr)
        sys.exit(1)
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


def pick_topic_folder(topic_tags: list[dict]) -> str:
    for tag in topic_tags:
        folder = TOPIC_FOLDER_MAP.get(tag["name"].lower())
        if folder:
            return folder
    return "arrays_and_hashing"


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
        print(f"File already exists: {filepath}")
        return filepath

    filepath.write_text(content)
    print(f"Created: {filepath}")
    return filepath


def resolve_slug(problem_input: str) -> str:
    if problem_input.isdigit():
        return fetch_slug_by_number(int(problem_input))
    return problem_input.strip().lower().replace(" ", "-")


def main():
    parser = argparse.ArgumentParser(
        description="Fetch a LeetCode problem and create a solution file."
    )
    parser.add_argument(
        "problem",
        help="Problem slug (e.g., 'two-sum') or number (e.g., '1')",
    )
    parser.add_argument(
        "--lang",
        choices=["python", "java"],
        default="python",
        help="Language for the solution file (default: python)",
    )
    args = parser.parse_args()

    slug = resolve_slug(args.problem)
    print(f"Fetching problem: {slug} ...")
    question = fetch_problem_by_slug(slug)
    print(f"  -> {question['questionFrontendId']}. {question['title']} ({question['difficulty']})")
    create_solution_file(question, args.lang)


if __name__ == "__main__":
    main()
