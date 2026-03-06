# Interview Preparation Workspace

A structured workspace for practicing coding interviews, system design, and behavioral questions.

## Sections

| Section | Path | Description |
|---------|------|-------------|
| [LeetCode](leetcode/) | `leetcode/` | Problems organized by topic, difficulty in filename |
| [OOP](oop/) | `oop/` | OOP principles, SOLID, design patterns (Python & Java) |
| [System Design](system_design/) | `system_design/` | Framework, concepts, and classic design problems |
| [Concurrency](concurrency/) | `concurrency/` | Threads, locks, async patterns (Python & Java) |
| [Database & SQL](database_and_sql/) | `database_and_sql/` | Normalization, indexing, query practice |
| [OS & Networking](os_and_networking/) | `os_and_networking/` | Processes, memory, TCP/IP, HTTP |
| [Behavioral](behavioral/) | `behavioral/` | STAR method, story bank, common questions |
| [Tools](tools/) | `tools/` | Problem fetchers (LeetCode, NeetCode, GFG) |

## Setup

```bash
# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate   # macOS/Linux
# .venv\Scripts\activate    # Windows

# Install dependencies
pip install -r tools/requirements.txt
```

## Tools / Fetchers

Make sure the virtual environment is activated before running fetchers.

```bash
# Fetch a single LeetCode problem (creates solution file in the right folder)
python tools/leetcode_fetcher.py two-sum
python tools/leetcode_fetcher.py 1 --lang java

# Batch-fetch by LeetCode topic and difficulty (from the full LC database)
python tools/leetcode_fetcher.py --topic array --difficulty hard --limit 50
python tools/leetcode_fetcher.py --topic dynamic-programming --difficulty medium --limit 20
python tools/leetcode_fetcher.py --topic tree --difficulty easy --dry-run
python tools/leetcode_fetcher.py --list-topics           # show all available tags

# Batch-fetch NeetCode 150 or Blind 75 problems (with optional filters)
python tools/neetcode_fetcher.py --list blind75 --difficulty easy
python tools/neetcode_fetcher.py --list neetcode150 --difficulty hard
python tools/neetcode_fetcher.py --list neetcode150 --topic "Arrays & Hashing" --dry-run

# Fetch GeeksForGeeks curated problem lists
python tools/gfg_fetcher.py --topic arrays
python tools/gfg_fetcher.py --list-topics
```

Duplicates are handled automatically -- if a solution file already exists, it is skipped.

## File Naming Convention (LeetCode)

`<problem_name>_<difficulty>.py` or `.java`

Examples: `two_sum_easy.py`, `merge_intervals_medium.java`

## Progress Tracker

### LeetCode Topics

- [ ] Arrays & Hashing
- [ ] Two Pointers
- [ ] Sliding Window
- [ ] Stack
- [ ] Binary Search
- [ ] Linked List
- [ ] Trees
- [ ] Tries
- [ ] Heap / Priority Queue
- [ ] Backtracking
- [ ] Graphs
- [ ] Dynamic Programming
- [ ] Greedy
- [ ] Intervals
- [ ] Math & Geometry
- [ ] Bit Manipulation

### Other Topics

- [ ] OOP Principles & Design Patterns
- [ ] System Design Concepts
- [ ] System Design Problems
- [ ] Concurrency & Multithreading
- [ ] Database & SQL
- [ ] OS & Networking Fundamentals
- [ ] Behavioral Interview Prep
