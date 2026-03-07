#!/usr/bin/env python3
"""
Generate structured study notes for interview preparation.

Generate all notes:
    python tools/notes_generator.py --all

Generate notes for a specific section:
    python tools/notes_generator.py --section aws
    python tools/notes_generator.py --section aws --category compute

List available sections and topics:
    python tools/notes_generator.py --list

Preview without writing:
    python tools/notes_generator.py --all --dry-run
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from topics import SECTIONS  # noqa: E402


def generate_topic_markdown(topic: dict) -> str:
    """Generate markdown content for a single topic using the hybrid template."""
    lines = [f"# {topic['title']}", ""]

    lines.extend(["## Overview", "", topic["overview"], ""])

    if topic.get("key_concepts"):
        lines.append("## Key Concepts")
        lines.append("")
        for name, desc in topic["key_concepts"]:
            lines.append(f"### {name}")
            lines.append("")
            lines.append(desc)
            lines.append("")

    if topic.get("best_practices"):
        lines.append("## Best Practices")
        lines.append("")
        for practice in topic["best_practices"]:
            lines.append(f"- {practice}")
        lines.append("")

    if topic.get("interview_questions"):
        lines.append("## Common Interview Questions")
        lines.append("")
        for q in topic["interview_questions"]:
            lines.append(f"- [ ] {q}")
        lines.append("")

    lines.extend([
        "## Deep Dive Notes",
        "",
        "<!-- TODO: Add your detailed notes, diagrams, and examples here -->",
        "",
    ])

    if topic.get("related"):
        lines.append("## Related Topics")
        lines.append("")
        for title, path in topic["related"]:
            lines.append(f"- [{title}]({path})")
        lines.append("")

    return "\n".join(lines)


def generate_readme(section: dict) -> str:
    """Generate a README.md for a section with a table of contents."""
    lines = [f"# {section['title']}", ""]

    if section.get("description"):
        lines.extend([section["description"], ""])

    lines.extend(["## Topics", ""])

    for cat_key, category in section["categories"].items():
        lines.append(f"### {category['title']}")
        lines.append("")
        lines.append("| Topic | File |")
        lines.append("|-------|------|")
        for topic in category["topics"]:
            path = f"{cat_key}/{topic['filename']}"
            lines.append(f"| {topic['title']} | [`{path}`]({path}) |")
        lines.append("")

    return "\n".join(lines)


def generate_section(
    section_key: str,
    section: dict,
    category_filter: str | None = None,
    dry_run: bool = False,
) -> int:
    """Generate all notes for a section. Returns count of files created."""
    base_dir = REPO_ROOT / section["base_dir"]
    created = 0

    for cat_key, category in section["categories"].items():
        if category_filter and cat_key != category_filter:
            continue

        cat_dir = base_dir / cat_key

        for topic in category["topics"]:
            filepath = cat_dir / topic["filename"]

            if filepath.exists():
                print(f"  SKIP    {filepath.relative_to(REPO_ROOT)}  (exists)")
                continue

            if dry_run:
                print(f"  WOULD CREATE  {filepath.relative_to(REPO_ROOT)}")
                created += 1
                continue

            cat_dir.mkdir(parents=True, exist_ok=True)
            content = generate_topic_markdown(topic)
            filepath.write_text(content)
            print(f"  CREATE  {filepath.relative_to(REPO_ROOT)}")
            created += 1

    readme_path = base_dir / "README.md"
    if not readme_path.exists():
        if dry_run:
            print(f"  WOULD CREATE  {readme_path.relative_to(REPO_ROOT)}")
        else:
            base_dir.mkdir(parents=True, exist_ok=True)
            content = generate_readme(section)
            readme_path.write_text(content)
            print(f"  CREATE  {readme_path.relative_to(REPO_ROOT)}")
        created += 1

    return created


def list_sections() -> None:
    """Print available sections and their topics."""
    for key, section in SECTIONS.items():
        print(f"\n{section['title']}  (--section {key})")
        if section.get("description"):
            print(f"  {section['description']}")
        for cat_key, category in section["categories"].items():
            print(f"\n  {category['title']}  (--category {cat_key})")
            for topic in category["topics"]:
                print(f"    - {topic['title']}  ({topic['filename']})")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate structured study notes for interview preparation.",
    )
    parser.add_argument(
        "--section",
        choices=list(SECTIONS.keys()),
        help="Generate notes for a specific section",
    )
    parser.add_argument(
        "--category",
        help="Filter to a specific category within a section",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Generate notes for all sections",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        dest="list_topics",
        help="List available sections and topics",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview what would be created without writing files",
    )

    args = parser.parse_args()

    if args.list_topics:
        list_sections()
        return

    if not args.section and not args.all:
        parser.error("Specify --section <name> or --all")

    if args.category and not args.section:
        parser.error("--category requires --section")

    total = 0

    if args.all:
        for key, section in SECTIONS.items():
            print(f"\n{'=' * 60}")
            print(f"  {section['title']}")
            print(f"{'=' * 60}")
            total += generate_section(key, section, dry_run=args.dry_run)
    else:
        section = SECTIONS[args.section]
        print(f"\n{'=' * 60}")
        print(f"  {section['title']}")
        print(f"{'=' * 60}")
        total += generate_section(
            args.section, section, args.category, args.dry_run,
        )

    verb = "would create" if args.dry_run else "created"
    print(f"\nDone! {total} files {verb}.")


if __name__ == "__main__":
    main()
