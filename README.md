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
| [AWS](aws/) | `aws/` | EC2, ECS, CDK, Kinesis, CloudWatch, and core AWS services |
| [Behavioral](behavioral/) | `behavioral/` | STAR method, story bank, common questions |
| [Tools](tools/) | `tools/` | Problem fetchers, notes generator |

## Setup

```bash
# Option A: one-command setup via Make
make setup

# Option B: manual setup
python3 -m venv .venv
source .venv/bin/activate   # macOS/Linux
pip install -r tools/requirements.txt
```

## Make Targets

```bash
make setup               # Create venv and install dependencies
make notes-all           # Generate study notes for ALL sections
make notes-aws           # Generate AWS notes only
make notes-system-design # Generate system design notes only
make notes-concurrency   # Generate concurrency notes only
make notes-db            # Generate database & SQL notes only
make notes-os            # Generate OS & networking notes only
make notes-behavioral    # Generate behavioral notes only
make fetch-blind75       # Fetch Blind 75 LeetCode problems
make fetch-nc150         # Fetch NeetCode 150 LeetCode problems
make all                 # Generate all notes + fetch NeetCode 150
```

## Tools / Fetchers

Make sure the virtual environment is activated before running tools directly.

```bash
# Generate study notes (hybrid: pre-written overviews + TODO deep-dive sections)
python tools/notes_generator.py --all                              # all sections
python tools/notes_generator.py --section aws                      # AWS only
python tools/notes_generator.py --section aws --category compute   # just compute
python tools/notes_generator.py --list                             # show available topics
python tools/notes_generator.py --all --dry-run                    # preview only

# Fetch a single LeetCode problem (creates solution file in the right folder)
python tools/leetcode_fetcher.py two-sum
python tools/leetcode_fetcher.py 1 --lang java

# Batch-fetch by LeetCode topic and difficulty (from the full LC database)
python tools/leetcode_fetcher.py --topic array --difficulty hard --limit 50
python tools/leetcode_fetcher.py --topic dynamic-programming --difficulty medium --limit 20
python tools/leetcode_fetcher.py --list-topics

# Batch-fetch NeetCode 150 or Blind 75 problems (with optional filters)
python tools/neetcode_fetcher.py --list blind75 --difficulty easy
python tools/neetcode_fetcher.py --list neetcode150 --difficulty hard

# Fetch GeeksForGeeks curated problem lists
python tools/gfg_fetcher.py --topic arrays
python tools/gfg_fetcher.py --list-topics
```

Duplicates are handled automatically -- if a file already exists, it is skipped.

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

### AWS

- [ ] IAM & Security
- [ ] VPC & Networking
- [ ] EC2 & Auto Scaling
- [ ] ECS & EKS
- [ ] Lambda
- [ ] CDK & CloudFormation
- [ ] CloudWatch Metrics, Logs & Alarms
- [ ] Kinesis Data Streams & Firehose
- [ ] S3, EBS, EFS
- [ ] RDS, DynamoDB, ElastiCache
- [ ] ELB, Route 53, CloudFront

### Other Topics

- [ ] OOP Principles & Design Patterns
- [ ] System Design Concepts
- [ ] System Design Problems
- [ ] Concurrency & Multithreading
- [ ] Database & SQL
- [ ] OS & Networking Fundamentals
- [ ] Behavioral Interview Prep
