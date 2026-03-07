SECTION = {
    "base_dir": "database_and_sql",
    "title": "Database & SQL",
    "description": "Relational database concepts, SQL query patterns, and database design principles.",
    "categories": {
        "concepts": {
            "title": "Core Concepts",
            "topics": [
                {
                    "filename": "normalization.md",
                    "title": "Normalization",
                    "overview": (
                        "Database normalization is a systematic process of organizing a relational database to reduce "
                        "data redundancy and improve data integrity. The process involves decomposing tables into smaller, "
                        "well-structured relations that satisfy a series of increasingly strict normal forms. Each normal "
                        "form builds on the previous one, addressing specific types of anomalies — insertion, update, and "
                        "deletion anomalies — that arise from poorly structured schemas.\n\n"
                        "The normal forms progress from First Normal Form (1NF), which requires atomic column values and "
                        "no repeating groups, through Second Normal Form (2NF), which eliminates partial dependencies on "
                        "composite keys, to Third Normal Form (3NF), which removes transitive dependencies. "
                        "Boyce-Codd Normal Form (BCNF) is a stricter version of 3NF that handles edge cases where a "
                        "non-trivial functional dependency has a determinant that is not a superkey. Most practical "
                        "database designs aim for 3NF or BCNF as a baseline.\n\n"
                        "Denormalization is the deliberate introduction of redundancy to improve read performance, "
                        "often employed in data warehousing, reporting systems, and high-traffic applications where "
                        "join operations become bottlenecks. The decision to denormalize requires careful analysis of "
                        "query patterns, update frequency, and consistency requirements. Understanding both normalization "
                        "and denormalization trade-offs is essential for designing schemas that balance integrity, "
                        "performance, and maintainability."
                    ),
                    "key_concepts": [
                        (
                            "First Normal Form (1NF)",
                            "A relation is in 1NF if all columns contain only atomic (indivisible) values and there are "
                            "no repeating groups or arrays. Each row must be uniquely identifiable, typically through a "
                            "primary key. Violations include storing comma-separated values in a single column or having "
                            "multiple columns for the same type of data (e.g., phone1, phone2, phone3)."
                        ),
                        (
                            "Second Normal Form (2NF)",
                            "A relation is in 2NF if it is in 1NF and every non-key attribute is fully functionally "
                            "dependent on the entire primary key, not just a part of it. This is only relevant for tables "
                            "with composite primary keys. Partial dependencies are resolved by decomposing the table so "
                            "that attributes dependent on only part of the key are moved to a separate table."
                        ),
                        (
                            "Third Normal Form (3NF)",
                            "A relation is in 3NF if it is in 2NF and no non-key attribute is transitively dependent on "
                            "the primary key. A transitive dependency occurs when a non-key attribute depends on another "
                            "non-key attribute, which in turn depends on the primary key. Removing transitive dependencies "
                            "prevents update anomalies where changing one fact requires updating multiple rows."
                        ),
                        (
                            "Boyce-Codd Normal Form (BCNF)",
                            "BCNF strengthens 3NF by requiring that for every non-trivial functional dependency X -> Y, "
                            "X must be a superkey. BCNF handles cases where 3NF allows anomalies due to overlapping "
                            "candidate keys. Decomposing into BCNF always preserves lossless joins but may not preserve "
                            "all functional dependencies."
                        ),
                        (
                            "Denormalization Trade-offs",
                            "Denormalization intentionally introduces redundancy to reduce the number of joins needed for "
                            "common queries, improving read performance at the cost of increased storage, more complex "
                            "update logic, and potential data inconsistency. Common techniques include adding derived "
                            "columns, duplicating data across tables, and using materialized views. Denormalization is "
                            "most appropriate for read-heavy workloads with infrequent writes."
                        ),
                    ],
                    "best_practices": [
                        "Design schemas in at least 3NF to prevent update anomalies, then selectively denormalize based on measured query performance.",
                        "Document all intentional denormalizations and the business reasons behind them to aid future maintenance.",
                        "Use functional dependency analysis to systematically identify normalization violations rather than relying on intuition.",
                        "Consider materialized views as an alternative to physical denormalization, providing precomputed results without altering base table structure.",
                    ],
                    "interview_questions": [
                        "Explain the differences between 1NF, 2NF, 3NF, and BCNF with examples.",
                        "What are the trade-offs between normalization and denormalization, and when would you choose each?",
                        "Given a table with redundant data, walk through the normalization process to reach 3NF.",
                        "How do functional dependencies relate to the normalization process?",
                    ],
                    "related": [
                        ("Indexing", "../concepts/indexing.md"),
                        ("ACID Transactions", "../concepts/acid_transactions.md"),
                    ],
                },
                {
                    "filename": "indexing.md",
                    "title": "Indexing",
                    "overview": (
                        "Database indexes are auxiliary data structures that dramatically speed up data retrieval "
                        "operations at the cost of additional storage and slower write performance. Without indexes, "
                        "the database must perform a full table scan to find matching rows, examining every row in the "
                        "table. With an appropriate index, the database can locate rows in logarithmic time or better, "
                        "reducing query latency from seconds to milliseconds on large tables.\n\n"
                        "The most common index type is the B-tree (or B+ tree), which maintains sorted data and supports "
                        "efficient point lookups, range scans, and ordered retrieval. Hash indexes provide O(1) average "
                        "lookup time for equality queries but do not support range scans. Composite indexes cover multiple "
                        "columns and are effective when queries filter or sort on those columns in the index's prefix "
                        "order. Covering indexes include all columns needed by a query, allowing the database to satisfy "
                        "the query entirely from the index without accessing the base table.\n\n"
                        "Understanding how the query planner uses indexes is essential for writing performant queries. "
                        "The EXPLAIN command reveals whether the planner chooses an index scan, a bitmap index scan, "
                        "or a sequential scan, along with estimated costs and row counts. Common pitfalls include indexing "
                        "columns that are rarely queried, creating redundant indexes, applying functions to indexed columns "
                        "in WHERE clauses (which prevents index usage), and neglecting to analyze index selectivity."
                    ),
                    "key_concepts": [
                        (
                            "B-Tree Indexes",
                            "B-tree (balanced tree) indexes are the default and most versatile index type in relational "
                            "databases. They store keys in sorted order across a balanced tree structure, providing O(log n) "
                            "lookup, insertion, and deletion. B+ tree variants store all values in leaf nodes linked "
                            "together, making range scans efficient by traversing the leaf chain sequentially."
                        ),
                        (
                            "Hash Indexes",
                            "Hash indexes map keys through a hash function to buckets, providing O(1) average-case "
                            "equality lookups. They are ideal for exact-match queries but cannot support range queries, "
                            "ordering, or partial key matching. PostgreSQL supports hash indexes but recommends B-tree "
                            "for most use cases due to B-tree's broader applicability."
                        ),
                        (
                            "Composite Indexes",
                            "A composite (multi-column) index covers multiple columns in a specified order. The index is "
                            "useful for queries that filter on the leftmost prefix of the indexed columns. Column order "
                            "matters significantly: an index on (A, B, C) supports queries filtering on A, (A, B), or "
                            "(A, B, C), but not on B or C alone. Choosing the right column order requires analyzing "
                            "query patterns."
                        ),
                        (
                            "Covering Indexes",
                            "A covering index includes all columns referenced by a query (in SELECT, WHERE, JOIN, and "
                            "ORDER BY clauses), enabling an index-only scan. The database reads all needed data from the "
                            "index without touching the base table, dramatically reducing I/O. Adding columns to an index "
                            "via INCLUDE (in PostgreSQL) makes it a covering index without affecting sort order."
                        ),
                        (
                            "EXPLAIN Plans",
                            "The EXPLAIN (or EXPLAIN ANALYZE) command shows the query planner's chosen execution strategy, "
                            "including which indexes are used, join methods, sort operations, and estimated versus actual "
                            "row counts and costs. Reading explain plans is the primary skill for diagnosing slow queries "
                            "and verifying that indexes are being utilized as intended."
                        ),
                    ],
                    "best_practices": [
                        "Create indexes based on actual query patterns, not speculatively — unused indexes waste storage and slow writes.",
                        "Use composite indexes with the most selective column first, and ensure queries match the leftmost prefix.",
                        "Regularly run EXPLAIN ANALYZE on critical queries to verify index usage and catch regressions after schema changes.",
                        "Avoid applying functions or type casts to indexed columns in WHERE clauses, as this typically prevents index usage.",
                        "Monitor index bloat and schedule periodic REINDEX or VACUUM operations in PostgreSQL to maintain performance.",
                    ],
                    "interview_questions": [
                        "How does a B-tree index differ from a hash index, and when would you use each?",
                        "Explain how composite indexes work and why column order matters.",
                        "What is a covering index, and how does it improve query performance?",
                        "How would you use EXPLAIN to diagnose a slow query?",
                        "What are the costs of having too many indexes on a table?",
                    ],
                    "related": [
                        ("Query Optimization", "../concepts/query_optimization.md"),
                        ("Normalization", "../concepts/normalization.md"),
                        ("SQL Joins", "../concepts/joins.md"),
                    ],
                },
                {
                    "filename": "acid_transactions.md",
                    "title": "ACID Transactions",
                    "overview": (
                        "ACID is an acronym for Atomicity, Consistency, Isolation, and Durability — four properties that "
                        "guarantee reliable processing of database transactions. These properties ensure that transactions "
                        "are processed correctly even in the face of system failures, power outages, and concurrent access "
                        "by multiple users. ACID compliance is a defining characteristic of relational database management "
                        "systems and is critical for applications that require strong data integrity guarantees.\n\n"
                        "Atomicity ensures that all operations within a transaction are treated as a single unit — either "
                        "all succeed or all are rolled back. Consistency ensures that a transaction brings the database "
                        "from one valid state to another, maintaining all defined rules and constraints. Durability "
                        "guarantees that once a transaction is committed, its effects persist even after a system crash, "
                        "typically achieved through write-ahead logging (WAL).\n\n"
                        "Isolation is the most nuanced ACID property, with multiple levels that trade off correctness "
                        "against performance. Read Uncommitted allows dirty reads, Read Committed prevents dirty reads, "
                        "Repeatable Read prevents non-repeatable reads, and Serializable provides full isolation as if "
                        "transactions executed serially. Most databases default to Read Committed, and choosing the right "
                        "isolation level is one of the most important decisions in database application design."
                    ),
                    "key_concepts": [
                        (
                            "Atomicity",
                            "Atomicity guarantees that a transaction is an indivisible unit of work. If any statement "
                            "within a transaction fails, all previous statements in that transaction are rolled back, "
                            "leaving the database unchanged. This is typically implemented using undo logs (rollback "
                            "segments) that record the original values of modified data, allowing the database to reverse "
                            "changes if the transaction does not complete successfully."
                        ),
                        (
                            "Consistency",
                            "Consistency ensures that transactions respect all database constraints, including primary "
                            "keys, foreign keys, unique constraints, check constraints, and triggers. A transaction that "
                            "would violate any constraint is rolled back. Consistency is partly enforced by the database "
                            "engine and partly by application-level logic that maintains business rules."
                        ),
                        (
                            "Isolation Levels",
                            "Isolation levels control how much transactions can see of each other's uncommitted or "
                            "recently committed changes. Read Uncommitted allows seeing uncommitted data (dirty reads). "
                            "Read Committed only sees committed data. Repeatable Read ensures that re-reading the same "
                            "row yields the same result within a transaction. Serializable provides the strongest "
                            "guarantee, ensuring that concurrent transactions produce the same result as some serial "
                            "execution order, typically using locks or MVCC with serialization conflict detection."
                        ),
                        (
                            "Durability",
                            "Durability guarantees that once a transaction commits, its changes survive any subsequent "
                            "failures. Databases achieve this through write-ahead logging (WAL), where changes are written "
                            "to a persistent log before being applied to the data files. Upon recovery, the database "
                            "replays the WAL to restore committed transactions and undo incomplete ones."
                        ),
                        (
                            "Phenomena: Dirty Reads, Non-Repeatable Reads, Phantom Reads",
                            "Dirty reads occur when a transaction reads data written by an uncommitted transaction. "
                            "Non-repeatable reads happen when a transaction re-reads a row and finds it changed by "
                            "another committed transaction. Phantom reads occur when a transaction re-executes a range "
                            "query and finds new rows inserted by another committed transaction. Higher isolation levels "
                            "prevent more of these phenomena but reduce concurrency."
                        ),
                    ],
                    "best_practices": [
                        "Use the lowest isolation level that still provides correct behavior for your application to maximize concurrency.",
                        "Keep transactions short to reduce lock contention and the risk of deadlocks.",
                        "Understand your database's default isolation level — PostgreSQL defaults to Read Committed, MySQL InnoDB to Repeatable Read.",
                        "Use explicit transaction boundaries (BEGIN/COMMIT/ROLLBACK) rather than relying on autocommit for multi-statement operations.",
                    ],
                    "interview_questions": [
                        "Explain each of the ACID properties with real-world examples.",
                        "What are the four SQL isolation levels, and what anomalies does each prevent?",
                        "How does write-ahead logging ensure durability?",
                        "When would you choose Serializable isolation over Read Committed, and what are the performance implications?",
                        "Explain the difference between dirty reads, non-repeatable reads, and phantom reads.",
                    ],
                    "related": [
                        ("Normalization", "../concepts/normalization.md"),
                        ("Query Optimization", "../concepts/query_optimization.md"),
                        ("SQL Joins", "../concepts/joins.md"),
                    ],
                },
                {
                    "filename": "joins.md",
                    "title": "SQL Joins",
                    "overview": (
                        "SQL joins are the fundamental mechanism for combining rows from two or more tables based on "
                        "related columns. Joins are central to the relational model, enabling normalized schemas where "
                        "data is spread across multiple tables to be queried as if it were a single denormalized dataset. "
                        "Mastering join semantics is essential for writing correct queries and understanding query "
                        "performance in relational databases.\n\n"
                        "The primary join types differ in how they handle non-matching rows. An inner join returns only "
                        "rows where the join condition matches in both tables. A left outer join returns all rows from "
                        "the left table plus matching rows from the right, filling with NULLs where no match exists. "
                        "Right outer join is the mirror image. Full outer join returns all rows from both tables, with "
                        "NULLs where either side lacks a match. Cross joins produce the Cartesian product of both tables. "
                        "Self joins allow a table to be joined with itself, useful for hierarchical or graph-like data.\n\n"
                        "Under the hood, the query planner selects a join algorithm based on table sizes, available "
                        "indexes, and statistics. Nested loop joins iterate through the inner table for each row of the "
                        "outer table, performing well for small tables or when an index exists on the join column. Hash "
                        "joins build an in-memory hash table from the smaller table and probe it with the larger table, "
                        "excelling at equi-joins on unsorted data. Merge joins sort both inputs and merge them, ideal "
                        "when data is already sorted or when the result must be ordered."
                    ),
                    "key_concepts": [
                        (
                            "Inner Join",
                            "An inner join returns only rows that have matching values in both tables based on the join "
                            "condition. Rows from either table that do not have a match are excluded from the result. "
                            "Inner joins are the most common join type and are used when you only want records that have "
                            "corresponding entries in both tables."
                        ),
                        (
                            "Outer Joins (Left, Right, Full)",
                            "Outer joins preserve rows from one or both tables even when no match exists. A LEFT JOIN "
                            "keeps all rows from the left table, a RIGHT JOIN keeps all rows from the right table, and "
                            "a FULL OUTER JOIN keeps all rows from both tables. Non-matching columns are filled with NULL. "
                            "Outer joins are essential for queries that must include records regardless of whether related "
                            "data exists."
                        ),
                        (
                            "Cross Join and Self Join",
                            "A cross join produces the Cartesian product of two tables — every row from the first table "
                            "is combined with every row from the second. Cross joins are rarely used intentionally due to "
                            "their explosive output size but are useful for generating combinations or test data. Self "
                            "joins join a table with itself using aliases, commonly used for comparing rows within the "
                            "same table or traversing hierarchical structures."
                        ),
                        (
                            "Nested Loop Join",
                            "The nested loop algorithm iterates through each row of the outer table and, for each row, "
                            "scans the inner table for matches. Its complexity is O(N*M) in the worst case but can be "
                            "very efficient when an index on the inner table's join column reduces the inner scan to "
                            "O(log M). It is the only algorithm that supports non-equi join conditions."
                        ),
                        (
                            "Hash Join and Merge Join",
                            "Hash join builds a hash table from the smaller (build) table, then probes it with each row "
                            "of the larger (probe) table, providing O(N+M) performance for equi-joins. Merge join sorts "
                            "both inputs on the join key and merges them in a single pass, also O(N+M) after sorting. "
                            "The query planner chooses between these algorithms based on data sizes, available indexes, "
                            "and memory constraints."
                        ),
                    ],
                    "best_practices": [
                        "Use explicit JOIN syntax (INNER JOIN, LEFT JOIN) instead of comma-separated tables in FROM for clarity and correctness.",
                        "Ensure join columns are indexed to avoid nested loop joins that scan the entire inner table.",
                        "Be careful with outer joins and WHERE clauses — filtering on the outer-joined table in WHERE effectively converts it to an inner join.",
                        "Understand the difference between ON and WHERE clauses in outer joins: ON filters during the join, WHERE filters after.",
                        "Use EXPLAIN to verify the join algorithm chosen by the query planner and ensure it matches expectations.",
                    ],
                    "interview_questions": [
                        "Explain the difference between INNER JOIN, LEFT JOIN, and FULL OUTER JOIN with examples.",
                        "What is a self join, and when would you use one?",
                        "Describe the three main join algorithms (nested loop, hash, merge) and when the query planner chooses each.",
                        "Why might adding a WHERE clause to an outer join change the results unexpectedly?",
                    ],
                    "related": [
                        ("Indexing", "../concepts/indexing.md"),
                        ("Query Optimization", "../concepts/query_optimization.md"),
                        ("Subqueries", "../queries/subqueries.md"),
                    ],
                },
                {
                    "filename": "query_optimization.md",
                    "title": "Query Optimization",
                    "overview": (
                        "Query optimization is the process of improving the performance of SQL queries by analyzing "
                        "execution plans, restructuring queries, and ensuring proper use of indexes. The database query "
                        "planner (or optimizer) transforms a SQL statement into an execution plan, choosing among many "
                        "possible strategies for accessing tables, performing joins, and ordering operations. Understanding "
                        "how the planner works is essential for writing queries that perform well at scale.\n\n"
                        "The EXPLAIN and EXPLAIN ANALYZE commands are the primary tools for understanding query performance. "
                        "EXPLAIN shows the planned execution strategy without running the query, while EXPLAIN ANALYZE "
                        "actually executes it and shows both estimated and actual row counts, timing, and buffer usage. "
                        "Key things to look for include sequential scans on large tables (suggesting a missing index), "
                        "mismatched row estimates (indicating stale statistics), and expensive sort or hash operations.\n\n"
                        "The N+1 query problem is one of the most common performance anti-patterns, particularly in "
                        "applications using ORMs. It occurs when a query fetches N parent records and then issues a "
                        "separate query for each parent to fetch related child records, resulting in N+1 total queries "
                        "instead of one or two. Batch operations, eager loading, and query restructuring are standard "
                        "solutions. Beyond individual query optimization, database-level strategies like connection "
                        "pooling, read replicas, and caching layers address performance at the architectural level."
                    ),
                    "key_concepts": [
                        (
                            "EXPLAIN / ANALYZE",
                            "EXPLAIN outputs the query execution plan chosen by the optimizer, showing the sequence of "
                            "operations (scans, joins, sorts, aggregations) and their estimated costs and row counts. "
                            "EXPLAIN ANALYZE runs the query and adds actual runtime statistics. Comparing estimated vs "
                            "actual values reveals stale statistics or cardinality estimation errors that may lead the "
                            "planner to choose suboptimal strategies."
                        ),
                        (
                            "Index Usage and Selectivity",
                            "The query planner uses index selectivity — the fraction of rows an index lookup returns — "
                            "to decide whether an index scan is cheaper than a sequential scan. High selectivity (few "
                            "matching rows) favors index scans; low selectivity may make a sequential scan cheaper due "
                            "to reduced random I/O. Functions, type casts, and expressions applied to indexed columns "
                            "often prevent index usage, requiring functional indexes."
                        ),
                        (
                            "Query Planner",
                            "The query planner evaluates multiple execution strategies and selects the one with the "
                            "lowest estimated cost. It considers available indexes, table statistics (row counts, "
                            "value distributions), join orders, and physical data layout. Keeping statistics up to date "
                            "via ANALYZE is crucial, as stale statistics lead to poor plan choices. Planner hints or "
                            "plan guides are available in some databases when the optimizer makes incorrect decisions."
                        ),
                        (
                            "N+1 Queries",
                            "The N+1 problem occurs when application code issues one query to fetch a list of records "
                            "and then N additional queries to fetch related data for each record individually. This "
                            "pattern generates excessive network round trips and database load. Solutions include JOIN-based "
                            "queries, batch loading (WHERE id IN (...)), and ORM-level eager loading directives that "
                            "prefetch related data in a single query."
                        ),
                        (
                            "Batch Operations",
                            "Batch operations combine multiple individual operations into a single database call, "
                            "drastically reducing network round trips and transaction overhead. Batch inserts, updates, "
                            "and deletes use multi-row syntax or COPY commands. ORMs support batching through bulk "
                            "operations APIs. Batching is one of the most effective optimizations for write-heavy "
                            "workloads."
                        ),
                    ],
                    "best_practices": [
                        "Run EXPLAIN ANALYZE on every slow query before attempting optimization to understand the actual execution plan.",
                        "Keep table statistics up to date by running ANALYZE regularly, especially after large data loads or schema changes.",
                        "Use eager loading or batch queries to eliminate N+1 query patterns in application code.",
                        "Profile query performance in a staging environment with production-like data volumes — small datasets hide performance problems.",
                        "Consider query result caching for expensive, rarely-changing queries rather than optimizing the query itself.",
                    ],
                    "interview_questions": [
                        "How would you diagnose and fix a slow SQL query?",
                        "What is the N+1 query problem, and what strategies can you use to solve it?",
                        "Explain how the database query planner decides between an index scan and a sequential scan.",
                        "What information does EXPLAIN ANALYZE provide that EXPLAIN alone does not?",
                    ],
                    "related": [
                        ("Indexing", "../concepts/indexing.md"),
                        ("SQL Joins", "../concepts/joins.md"),
                        ("Window Functions", "../queries/window_functions.md"),
                    ],
                },
            ],
        },
        "queries": {
            "title": "SQL Query Patterns",
            "topics": [
                {
                    "filename": "window_functions.md",
                    "title": "Window Functions",
                    "overview": (
                        "Window functions perform calculations across a set of rows that are related to the current row, "
                        "without collapsing the result set as GROUP BY does. Each row retains its identity while gaining "
                        "access to aggregated or positional information from a defined window of rows. Window functions "
                        "are one of the most powerful features in SQL, enabling complex analytical queries that would "
                        "otherwise require multiple self-joins or subqueries.\n\n"
                        "The OVER clause defines the window for each function, specifying how rows are partitioned "
                        "(PARTITION BY) and ordered (ORDER BY). Ranking functions like ROW_NUMBER, RANK, and DENSE_RANK "
                        "assign sequential numbers to rows within each partition, differing in how they handle ties. "
                        "Navigation functions like LAG and LEAD access values from preceding or following rows without "
                        "a self-join. NTILE distributes rows into a specified number of approximately equal groups.\n\n"
                        "Window functions also support frame specifications (ROWS BETWEEN or RANGE BETWEEN) that define "
                        "a sliding window relative to the current row. This enables running totals, moving averages, "
                        "cumulative sums, and other calculations that depend on a window of surrounding rows. Frame "
                        "specifications can reference UNBOUNDED PRECEDING, N PRECEDING, CURRENT ROW, N FOLLOWING, and "
                        "UNBOUNDED FOLLOWING, providing fine-grained control over the calculation window."
                    ),
                    "key_concepts": [
                        (
                            "ROW_NUMBER, RANK, DENSE_RANK",
                            "ROW_NUMBER assigns a unique sequential integer to each row within a partition, with no "
                            "gaps. RANK assigns the same number to tied rows but leaves gaps (e.g., 1, 2, 2, 4). "
                            "DENSE_RANK also handles ties but without gaps (e.g., 1, 2, 2, 3). These functions are "
                            "commonly used for pagination, deduplication (selecting the first row per group), and "
                            "top-N queries."
                        ),
                        (
                            "LAG and LEAD",
                            "LAG(column, offset, default) accesses a column value from a row that precedes the current "
                            "row by the specified offset within the partition. LEAD does the same for following rows. "
                            "These functions are invaluable for calculating differences between consecutive rows, such "
                            "as day-over-day changes, session durations, or inter-event intervals, without self-joins."
                        ),
                        (
                            "NTILE",
                            "NTILE(n) distributes the rows in an ordered partition into n approximately equal groups, "
                            "assigning each row a bucket number from 1 to n. It is useful for creating percentiles, "
                            "quartiles, or deciles. If the number of rows is not evenly divisible by n, earlier buckets "
                            "receive one extra row."
                        ),
                        (
                            "Running Totals and Moving Averages",
                            "By combining aggregate functions (SUM, AVG, COUNT) with window frame specifications, you "
                            "can compute running totals (SUM with ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW), "
                            "moving averages (AVG with ROWS BETWEEN N PRECEDING AND CURRENT ROW), and other sliding "
                            "window calculations. These patterns are essential for time-series analysis, financial "
                            "reporting, and trend detection."
                        ),
                    ],
                    "best_practices": [
                        "Use ROW_NUMBER with a CTE or subquery for reliable pagination and deduplication instead of LIMIT/OFFSET.",
                        "Specify explicit frame clauses (ROWS BETWEEN) when using aggregate window functions to avoid unexpected default behavior.",
                        "Partition window functions by the appropriate grouping column to prevent calculations spanning unrelated groups.",
                        "Prefer LAG/LEAD over self-joins for row-to-row comparisons — they are more readable and typically more efficient.",
                    ],
                    "interview_questions": [
                        "What is the difference between ROW_NUMBER, RANK, and DENSE_RANK?",
                        "Write a query to find the second-highest salary in each department using a window function.",
                        "How would you compute a 7-day moving average of daily sales using window functions?",
                        "Explain the difference between ROWS and RANGE in a window frame specification.",
                    ],
                    "related": [
                        ("Aggregations", "../queries/aggregations.md"),
                        ("CTEs", "../queries/ctes.md"),
                        ("Query Optimization", "../concepts/query_optimization.md"),
                    ],
                },
                {
                    "filename": "aggregations.md",
                    "title": "Aggregations",
                    "overview": (
                        "SQL aggregations collapse multiple rows into summary values using functions like COUNT, SUM, "
                        "AVG, MIN, and MAX. The GROUP BY clause partitions rows into groups based on one or more columns, "
                        "and aggregate functions compute a single value per group. HAVING filters groups after aggregation, "
                        "analogous to how WHERE filters rows before aggregation. Aggregations are foundational to "
                        "reporting, analytics, and data summarization in relational databases.\n\n"
                        "Advanced grouping operations extend basic GROUP BY to produce multiple levels of aggregation "
                        "in a single query. ROLLUP generates subtotals and a grand total along a hierarchy of columns "
                        "(e.g., year, quarter, month). CUBE generates subtotals for all possible combinations of the "
                        "grouped columns. GROUPING SETS allows you to specify exactly which combinations of columns to "
                        "group by, providing maximum flexibility without computing unnecessary combinations.\n\n"
                        "Understanding the logical order of SQL execution is critical when working with aggregations: "
                        "FROM and JOIN execute first, then WHERE filters rows, then GROUP BY forms groups, then aggregate "
                        "functions compute values, then HAVING filters groups, and finally SELECT and ORDER BY produce "
                        "the output. This order explains why you cannot use aggregate functions in WHERE clauses (rows "
                        "have not been grouped yet) and why aliases defined in SELECT are not available in HAVING in "
                        "some databases."
                    ),
                    "key_concepts": [
                        (
                            "GROUP BY and HAVING",
                            "GROUP BY partitions the result set into groups where all rows share the same values in the "
                            "grouped columns. Every column in the SELECT list must either appear in GROUP BY or be used "
                            "inside an aggregate function. HAVING applies conditions to groups after aggregation, allowing "
                            "you to filter out groups that do not meet criteria like minimum count or total value."
                        ),
                        (
                            "ROLLUP",
                            "ROLLUP generates subtotals along a hierarchy of grouping columns, from the most detailed "
                            "level to a grand total. GROUP BY ROLLUP(year, quarter, month) produces groups for "
                            "(year, quarter, month), (year, quarter), (year), and (). It is particularly useful for "
                            "reports that show data at multiple levels of granularity with subtotals."
                        ),
                        (
                            "CUBE",
                            "CUBE generates subtotals for every possible combination of the specified grouping columns. "
                            "GROUP BY CUBE(region, product) produces groups for (region, product), (region), (product), "
                            "and (). This is more exhaustive than ROLLUP and is useful for multidimensional analysis "
                            "where you need subtotals across all dimension combinations."
                        ),
                        (
                            "GROUPING SETS",
                            "GROUPING SETS lets you specify the exact combinations of grouping columns you want, "
                            "combining the flexibility of multiple GROUP BY queries into one. GROUP BY GROUPING SETS "
                            "((region, product), (region), ()) is equivalent to a UNION ALL of three separate GROUP BY "
                            "queries. The GROUPING() function identifies which columns are aggregated in each row."
                        ),
                    ],
                    "best_practices": [
                        "Use HAVING to filter aggregated results instead of wrapping the query in a subquery with a WHERE clause.",
                        "Prefer GROUPING SETS over multiple UNION ALL queries for multi-level aggregations — it is more efficient and easier to maintain.",
                        "Be aware of NULLs in aggregation: most aggregate functions ignore NULLs (except COUNT(*)), which can lead to unexpected results.",
                        "Use FILTER (WHERE ...) syntax (PostgreSQL) or CASE expressions inside aggregates for conditional aggregation.",
                    ],
                    "interview_questions": [
                        "What is the difference between WHERE and HAVING in a SQL query?",
                        "Explain the difference between ROLLUP, CUBE, and GROUPING SETS with examples.",
                        "How do aggregate functions handle NULL values?",
                        "Write a query that shows total sales by region with subtotals and a grand total.",
                    ],
                    "related": [
                        ("Window Functions", "../queries/window_functions.md"),
                        ("Subqueries", "../queries/subqueries.md"),
                        ("CTEs", "../queries/ctes.md"),
                    ],
                },
                {
                    "filename": "subqueries.md",
                    "title": "Subqueries",
                    "overview": (
                        "Subqueries (also called nested queries or inner queries) are SQL queries embedded within another "
                        "query. They can appear in SELECT, FROM, WHERE, and HAVING clauses, enabling complex data "
                        "retrieval that would be difficult or impossible with a single-level query. Subqueries provide "
                        "modularity by breaking complex logic into smaller, composable pieces, though CTEs often provide "
                        "a more readable alternative for complex cases.\n\n"
                        "Non-correlated subqueries are independent of the outer query and execute once, with their result "
                        "used by the outer query. Correlated subqueries reference columns from the outer query and execute "
                        "once for each row processed by the outer query, which can be expensive but is sometimes necessary "
                        "for row-by-row comparisons. The EXISTS operator tests whether a subquery returns any rows and is "
                        "often more efficient than IN for checking existence, especially with large datasets, because it "
                        "can short-circuit after finding the first match.\n\n"
                        "Scalar subqueries return a single value and can be used anywhere a scalar expression is expected, "
                        "such as in SELECT lists or WHERE comparisons. Derived tables (subqueries in the FROM clause) "
                        "create temporary result sets that the outer query can join or filter against. Understanding when "
                        "to use subqueries versus joins versus CTEs, and how the optimizer handles each, is key to writing "
                        "both correct and performant SQL."
                    ),
                    "key_concepts": [
                        (
                            "Correlated vs Non-Correlated",
                            "A non-correlated subquery is independent and can be executed once, with its result reused "
                            "by the outer query. A correlated subquery references columns from the outer query, making "
                            "it dependent on the outer query's current row. The database conceptually re-executes the "
                            "correlated subquery for each outer row, though optimizers may transform it into a join "
                            "internally."
                        ),
                        (
                            "EXISTS vs IN",
                            "EXISTS returns true if the subquery produces any rows and stops scanning as soon as it "
                            "finds a match, making it efficient for existence checks on large tables. IN compares a "
                            "value against a list of values returned by the subquery. For large result sets, EXISTS "
                            "typically outperforms IN because it short-circuits. However, modern optimizers often "
                            "transform one into the other when it is advantageous."
                        ),
                        (
                            "Scalar Subqueries",
                            "A scalar subquery returns exactly one row and one column, producing a single value. It "
                            "can be used in SELECT lists, WHERE conditions, or anywhere a single value is expected. If "
                            "a scalar subquery returns more than one row, the database raises an error. Scalar subqueries "
                            "are useful for computing per-row values that depend on aggregated data from another table."
                        ),
                        (
                            "Derived Tables",
                            "A derived table is a subquery in the FROM clause that produces a temporary result set "
                            "the outer query treats as a regular table. Derived tables must be aliased and can be "
                            "joined with other tables. They are useful for pre-filtering or pre-aggregating data before "
                            "the main query logic is applied, though CTEs often provide the same functionality with "
                            "better readability."
                        ),
                    ],
                    "best_practices": [
                        "Prefer EXISTS over IN when checking for the existence of related rows in large tables for better short-circuit performance.",
                        "Consider replacing correlated subqueries with JOINs when possible, as joins often allow the optimizer more flexibility.",
                        "Use CTEs instead of deeply nested subqueries to improve readability and maintainability.",
                        "Ensure scalar subqueries are guaranteed to return at most one row to avoid runtime errors.",
                        "Use EXPLAIN to compare the execution plans of equivalent subquery and join formulations.",
                    ],
                    "interview_questions": [
                        "What is the difference between a correlated and a non-correlated subquery?",
                        "When would you use EXISTS instead of IN, and why?",
                        "Rewrite a correlated subquery as a JOIN and explain the performance implications.",
                        "What is a derived table, and how does it differ from a CTE?",
                    ],
                    "related": [
                        ("CTEs", "../queries/ctes.md"),
                        ("SQL Joins", "../concepts/joins.md"),
                        ("Window Functions", "../queries/window_functions.md"),
                    ],
                },
                {
                    "filename": "ctes.md",
                    "title": "CTEs (Common Table Expressions)",
                    "overview": (
                        "Common Table Expressions (CTEs) are named temporary result sets defined with the WITH clause "
                        "that exist only for the duration of a single SQL statement. CTEs improve readability by allowing "
                        "complex queries to be broken into named, logical steps that are easier to understand and "
                        "maintain. They can reference each other sequentially within the same WITH block and can be "
                        "referenced multiple times in the main query, though whether the database materializes or "
                        "inlines them varies by implementation.\n\n"
                        "Recursive CTEs are a particularly powerful extension that enables queries over hierarchical "
                        "or graph-structured data. A recursive CTE consists of an anchor member (the base case) and "
                        "a recursive member that references the CTE itself. The database iteratively evaluates the "
                        "recursive member, adding new rows to the result until no more rows are produced. This pattern "
                        "is essential for traversing trees (organizational hierarchies, category trees, bill of "
                        "materials) and graphs (finding paths, transitive closures).\n\n"
                        "The materialization behavior of CTEs is an important performance consideration. PostgreSQL "
                        "historically materialized CTEs by default (computing the result once and storing it in a "
                        "temp table), which could be an optimization fence preventing predicate pushdown. Starting "
                        "with PostgreSQL 12, non-recursive CTEs referenced once are automatically inlined. MySQL "
                        "and SQL Server may inline or materialize CTEs depending on their optimizer's analysis. "
                        "Understanding and controlling this behavior is important for query performance tuning."
                    ),
                    "key_concepts": [
                        (
                            "WITH Clause",
                            "The WITH clause defines one or more CTEs at the beginning of a SELECT, INSERT, UPDATE, or "
                            "DELETE statement. Each CTE has a name and a query body, and subsequent CTEs in the same "
                            "WITH block can reference previously defined CTEs. The main query then references CTEs by "
                            "name as if they were tables or views. CTEs make complex queries modular and self-documenting."
                        ),
                        (
                            "Recursive CTEs",
                            "A recursive CTE uses the syntax WITH RECURSIVE and has two parts: an anchor member that "
                            "provides the initial rows, and a recursive member that references the CTE to produce "
                            "additional rows. Execution alternates between the recursive member and the working table "
                            "until no new rows are generated. A MAXRECURSION limit or explicit termination condition "
                            "prevents infinite loops. Recursive CTEs are the standard SQL solution for hierarchical "
                            "queries."
                        ),
                        (
                            "Materialized vs Non-Materialized",
                            "A materialized CTE is computed once and stored as a temporary result set, which can be "
                            "beneficial when the CTE is referenced multiple times or when it acts as an optimization "
                            "fence. A non-materialized (inlined) CTE is folded into the main query, allowing the "
                            "optimizer to push predicates and other optimizations through it. PostgreSQL supports "
                            "MATERIALIZED and NOT MATERIALIZED hints to control this behavior."
                        ),
                        (
                            "CTE vs Subquery vs View",
                            "CTEs, subqueries, and views all define reusable result sets but differ in scope and "
                            "persistence. CTEs exist only within a single statement and improve readability over inline "
                            "subqueries. Subqueries are embedded directly in the query. Views are persistent database "
                            "objects that encapsulate a query definition. For one-time complex queries, CTEs offer the "
                            "best balance of readability and flexibility."
                        ),
                    ],
                    "best_practices": [
                        "Use CTEs to break complex queries into named logical steps rather than deeply nesting subqueries.",
                        "Always include a termination condition in recursive CTEs and set MAXRECURSION limits to prevent infinite loops.",
                        "Be aware of your database's CTE materialization behavior and use MATERIALIZED/NOT MATERIALIZED hints when performance matters.",
                        "Prefer CTEs over temporary tables for intermediate results that are only needed within a single statement.",
                    ],
                    "interview_questions": [
                        "What is a CTE, and how does it differ from a subquery or a temporary table?",
                        "Write a recursive CTE to traverse an employee hierarchy and show each employee's management chain.",
                        "Explain the performance implications of CTE materialization and when you might want to control it.",
                        "When would you choose a CTE over a view for encapsulating query logic?",
                        "How do you prevent infinite recursion in a recursive CTE?",
                    ],
                    "related": [
                        ("Subqueries", "../queries/subqueries.md"),
                        ("Window Functions", "../queries/window_functions.md"),
                        ("Query Optimization", "../concepts/query_optimization.md"),
                    ],
                },
            ],
        },
    },
}
