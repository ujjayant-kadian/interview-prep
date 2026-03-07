# Indexing

## Overview

Database indexes are auxiliary data structures that dramatically speed up data retrieval operations at the cost of additional storage and slower write performance. Without indexes, the database must perform a full table scan to find matching rows, examining every row in the table. With an appropriate index, the database can locate rows in logarithmic time or better, reducing query latency from seconds to milliseconds on large tables.

The most common index type is the B-tree (or B+ tree), which maintains sorted data and supports efficient point lookups, range scans, and ordered retrieval. Hash indexes provide O(1) average lookup time for equality queries but do not support range scans. Composite indexes cover multiple columns and are effective when queries filter or sort on those columns in the index's prefix order. Covering indexes include all columns needed by a query, allowing the database to satisfy the query entirely from the index without accessing the base table.

Understanding how the query planner uses indexes is essential for writing performant queries. The EXPLAIN command reveals whether the planner chooses an index scan, a bitmap index scan, or a sequential scan, along with estimated costs and row counts. Common pitfalls include indexing columns that are rarely queried, creating redundant indexes, applying functions to indexed columns in WHERE clauses (which prevents index usage), and neglecting to analyze index selectivity.

## Key Concepts

### B-Tree Indexes

B-tree (balanced tree) indexes are the default and most versatile index type in relational databases. They store keys in sorted order across a balanced tree structure, providing O(log n) lookup, insertion, and deletion. B+ tree variants store all values in leaf nodes linked together, making range scans efficient by traversing the leaf chain sequentially.

### Hash Indexes

Hash indexes map keys through a hash function to buckets, providing O(1) average-case equality lookups. They are ideal for exact-match queries but cannot support range queries, ordering, or partial key matching. PostgreSQL supports hash indexes but recommends B-tree for most use cases due to B-tree's broader applicability.

### Composite Indexes

A composite (multi-column) index covers multiple columns in a specified order. The index is useful for queries that filter on the leftmost prefix of the indexed columns. Column order matters significantly: an index on (A, B, C) supports queries filtering on A, (A, B), or (A, B, C), but not on B or C alone. Choosing the right column order requires analyzing query patterns.

### Covering Indexes

A covering index includes all columns referenced by a query (in SELECT, WHERE, JOIN, and ORDER BY clauses), enabling an index-only scan. The database reads all needed data from the index without touching the base table, dramatically reducing I/O. Adding columns to an index via INCLUDE (in PostgreSQL) makes it a covering index without affecting sort order.

### EXPLAIN Plans

The EXPLAIN (or EXPLAIN ANALYZE) command shows the query planner's chosen execution strategy, including which indexes are used, join methods, sort operations, and estimated versus actual row counts and costs. Reading explain plans is the primary skill for diagnosing slow queries and verifying that indexes are being utilized as intended.

## Best Practices

- Create indexes based on actual query patterns, not speculatively — unused indexes waste storage and slow writes.
- Use composite indexes with the most selective column first, and ensure queries match the leftmost prefix.
- Regularly run EXPLAIN ANALYZE on critical queries to verify index usage and catch regressions after schema changes.
- Avoid applying functions or type casts to indexed columns in WHERE clauses, as this typically prevents index usage.
- Monitor index bloat and schedule periodic REINDEX or VACUUM operations in PostgreSQL to maintain performance.

## Common Interview Questions

- [ ] How does a B-tree index differ from a hash index, and when would you use each?
- [ ] Explain how composite indexes work and why column order matters.
- [ ] What is a covering index, and how does it improve query performance?
- [ ] How would you use EXPLAIN to diagnose a slow query?
- [ ] What are the costs of having too many indexes on a table?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Query Optimization](../concepts/query_optimization.md)
- [Normalization](../concepts/normalization.md)
- [SQL Joins](../concepts/joins.md)
