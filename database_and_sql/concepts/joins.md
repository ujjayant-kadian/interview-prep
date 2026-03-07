# SQL Joins

## Overview

SQL joins are the fundamental mechanism for combining rows from two or more tables based on related columns. Joins are central to the relational model, enabling normalized schemas where data is spread across multiple tables to be queried as if it were a single denormalized dataset. Mastering join semantics is essential for writing correct queries and understanding query performance in relational databases.

The primary join types differ in how they handle non-matching rows. An inner join returns only rows where the join condition matches in both tables. A left outer join returns all rows from the left table plus matching rows from the right, filling with NULLs where no match exists. Right outer join is the mirror image. Full outer join returns all rows from both tables, with NULLs where either side lacks a match. Cross joins produce the Cartesian product of both tables. Self joins allow a table to be joined with itself, useful for hierarchical or graph-like data.

Under the hood, the query planner selects a join algorithm based on table sizes, available indexes, and statistics. Nested loop joins iterate through the inner table for each row of the outer table, performing well for small tables or when an index exists on the join column. Hash joins build an in-memory hash table from the smaller table and probe it with the larger table, excelling at equi-joins on unsorted data. Merge joins sort both inputs and merge them, ideal when data is already sorted or when the result must be ordered.

## Key Concepts

### Inner Join

An inner join returns only rows that have matching values in both tables based on the join condition. Rows from either table that do not have a match are excluded from the result. Inner joins are the most common join type and are used when you only want records that have corresponding entries in both tables.

### Outer Joins (Left, Right, Full)

Outer joins preserve rows from one or both tables even when no match exists. A LEFT JOIN keeps all rows from the left table, a RIGHT JOIN keeps all rows from the right table, and a FULL OUTER JOIN keeps all rows from both tables. Non-matching columns are filled with NULL. Outer joins are essential for queries that must include records regardless of whether related data exists.

### Cross Join and Self Join

A cross join produces the Cartesian product of two tables — every row from the first table is combined with every row from the second. Cross joins are rarely used intentionally due to their explosive output size but are useful for generating combinations or test data. Self joins join a table with itself using aliases, commonly used for comparing rows within the same table or traversing hierarchical structures.

### Nested Loop Join

The nested loop algorithm iterates through each row of the outer table and, for each row, scans the inner table for matches. Its complexity is O(N*M) in the worst case but can be very efficient when an index on the inner table's join column reduces the inner scan to O(log M). It is the only algorithm that supports non-equi join conditions.

### Hash Join and Merge Join

Hash join builds a hash table from the smaller (build) table, then probes it with each row of the larger (probe) table, providing O(N+M) performance for equi-joins. Merge join sorts both inputs on the join key and merges them in a single pass, also O(N+M) after sorting. The query planner chooses between these algorithms based on data sizes, available indexes, and memory constraints.

## Best Practices

- Use explicit JOIN syntax (INNER JOIN, LEFT JOIN) instead of comma-separated tables in FROM for clarity and correctness.
- Ensure join columns are indexed to avoid nested loop joins that scan the entire inner table.
- Be careful with outer joins and WHERE clauses — filtering on the outer-joined table in WHERE effectively converts it to an inner join.
- Understand the difference between ON and WHERE clauses in outer joins: ON filters during the join, WHERE filters after.
- Use EXPLAIN to verify the join algorithm chosen by the query planner and ensure it matches expectations.

## Common Interview Questions

- [ ] Explain the difference between INNER JOIN, LEFT JOIN, and FULL OUTER JOIN with examples.
- [ ] What is a self join, and when would you use one?
- [ ] Describe the three main join algorithms (nested loop, hash, merge) and when the query planner chooses each.
- [ ] Why might adding a WHERE clause to an outer join change the results unexpectedly?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Indexing](../concepts/indexing.md)
- [Query Optimization](../concepts/query_optimization.md)
- [Subqueries](../queries/subqueries.md)
