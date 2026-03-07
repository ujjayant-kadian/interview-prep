# Query Optimization

## Overview

Query optimization is the process of improving the performance of SQL queries by analyzing execution plans, restructuring queries, and ensuring proper use of indexes. The database query planner (or optimizer) transforms a SQL statement into an execution plan, choosing among many possible strategies for accessing tables, performing joins, and ordering operations. Understanding how the planner works is essential for writing queries that perform well at scale.

The EXPLAIN and EXPLAIN ANALYZE commands are the primary tools for understanding query performance. EXPLAIN shows the planned execution strategy without running the query, while EXPLAIN ANALYZE actually executes it and shows both estimated and actual row counts, timing, and buffer usage. Key things to look for include sequential scans on large tables (suggesting a missing index), mismatched row estimates (indicating stale statistics), and expensive sort or hash operations.

The N+1 query problem is one of the most common performance anti-patterns, particularly in applications using ORMs. It occurs when a query fetches N parent records and then issues a separate query for each parent to fetch related child records, resulting in N+1 total queries instead of one or two. Batch operations, eager loading, and query restructuring are standard solutions. Beyond individual query optimization, database-level strategies like connection pooling, read replicas, and caching layers address performance at the architectural level.

## Key Concepts

### EXPLAIN / ANALYZE

EXPLAIN outputs the query execution plan chosen by the optimizer, showing the sequence of operations (scans, joins, sorts, aggregations) and their estimated costs and row counts. EXPLAIN ANALYZE runs the query and adds actual runtime statistics. Comparing estimated vs actual values reveals stale statistics or cardinality estimation errors that may lead the planner to choose suboptimal strategies.

### Index Usage and Selectivity

The query planner uses index selectivity — the fraction of rows an index lookup returns — to decide whether an index scan is cheaper than a sequential scan. High selectivity (few matching rows) favors index scans; low selectivity may make a sequential scan cheaper due to reduced random I/O. Functions, type casts, and expressions applied to indexed columns often prevent index usage, requiring functional indexes.

### Query Planner

The query planner evaluates multiple execution strategies and selects the one with the lowest estimated cost. It considers available indexes, table statistics (row counts, value distributions), join orders, and physical data layout. Keeping statistics up to date via ANALYZE is crucial, as stale statistics lead to poor plan choices. Planner hints or plan guides are available in some databases when the optimizer makes incorrect decisions.

### N+1 Queries

The N+1 problem occurs when application code issues one query to fetch a list of records and then N additional queries to fetch related data for each record individually. This pattern generates excessive network round trips and database load. Solutions include JOIN-based queries, batch loading (WHERE id IN (...)), and ORM-level eager loading directives that prefetch related data in a single query.

### Batch Operations

Batch operations combine multiple individual operations into a single database call, drastically reducing network round trips and transaction overhead. Batch inserts, updates, and deletes use multi-row syntax or COPY commands. ORMs support batching through bulk operations APIs. Batching is one of the most effective optimizations for write-heavy workloads.

## Best Practices

- Run EXPLAIN ANALYZE on every slow query before attempting optimization to understand the actual execution plan.
- Keep table statistics up to date by running ANALYZE regularly, especially after large data loads or schema changes.
- Use eager loading or batch queries to eliminate N+1 query patterns in application code.
- Profile query performance in a staging environment with production-like data volumes — small datasets hide performance problems.
- Consider query result caching for expensive, rarely-changing queries rather than optimizing the query itself.

## Common Interview Questions

- [ ] How would you diagnose and fix a slow SQL query?
- [ ] What is the N+1 query problem, and what strategies can you use to solve it?
- [ ] Explain how the database query planner decides between an index scan and a sequential scan.
- [ ] What information does EXPLAIN ANALYZE provide that EXPLAIN alone does not?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Indexing](../concepts/indexing.md)
- [SQL Joins](../concepts/joins.md)
- [Window Functions](../queries/window_functions.md)
