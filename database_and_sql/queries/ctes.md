# CTEs (Common Table Expressions)

## Overview

Common Table Expressions (CTEs) are named temporary result sets defined with the WITH clause that exist only for the duration of a single SQL statement. CTEs improve readability by allowing complex queries to be broken into named, logical steps that are easier to understand and maintain. They can reference each other sequentially within the same WITH block and can be referenced multiple times in the main query, though whether the database materializes or inlines them varies by implementation.

Recursive CTEs are a particularly powerful extension that enables queries over hierarchical or graph-structured data. A recursive CTE consists of an anchor member (the base case) and a recursive member that references the CTE itself. The database iteratively evaluates the recursive member, adding new rows to the result until no more rows are produced. This pattern is essential for traversing trees (organizational hierarchies, category trees, bill of materials) and graphs (finding paths, transitive closures).

The materialization behavior of CTEs is an important performance consideration. PostgreSQL historically materialized CTEs by default (computing the result once and storing it in a temp table), which could be an optimization fence preventing predicate pushdown. Starting with PostgreSQL 12, non-recursive CTEs referenced once are automatically inlined. MySQL and SQL Server may inline or materialize CTEs depending on their optimizer's analysis. Understanding and controlling this behavior is important for query performance tuning.

## Key Concepts

### WITH Clause

The WITH clause defines one or more CTEs at the beginning of a SELECT, INSERT, UPDATE, or DELETE statement. Each CTE has a name and a query body, and subsequent CTEs in the same WITH block can reference previously defined CTEs. The main query then references CTEs by name as if they were tables or views. CTEs make complex queries modular and self-documenting.

### Recursive CTEs

A recursive CTE uses the syntax WITH RECURSIVE and has two parts: an anchor member that provides the initial rows, and a recursive member that references the CTE to produce additional rows. Execution alternates between the recursive member and the working table until no new rows are generated. A MAXRECURSION limit or explicit termination condition prevents infinite loops. Recursive CTEs are the standard SQL solution for hierarchical queries.

### Materialized vs Non-Materialized

A materialized CTE is computed once and stored as a temporary result set, which can be beneficial when the CTE is referenced multiple times or when it acts as an optimization fence. A non-materialized (inlined) CTE is folded into the main query, allowing the optimizer to push predicates and other optimizations through it. PostgreSQL supports MATERIALIZED and NOT MATERIALIZED hints to control this behavior.

### CTE vs Subquery vs View

CTEs, subqueries, and views all define reusable result sets but differ in scope and persistence. CTEs exist only within a single statement and improve readability over inline subqueries. Subqueries are embedded directly in the query. Views are persistent database objects that encapsulate a query definition. For one-time complex queries, CTEs offer the best balance of readability and flexibility.

## Best Practices

- Use CTEs to break complex queries into named logical steps rather than deeply nesting subqueries.
- Always include a termination condition in recursive CTEs and set MAXRECURSION limits to prevent infinite loops.
- Be aware of your database's CTE materialization behavior and use MATERIALIZED/NOT MATERIALIZED hints when performance matters.
- Prefer CTEs over temporary tables for intermediate results that are only needed within a single statement.

## Common Interview Questions

- [ ] What is a CTE, and how does it differ from a subquery or a temporary table?
- [ ] Write a recursive CTE to traverse an employee hierarchy and show each employee's management chain.
- [ ] Explain the performance implications of CTE materialization and when you might want to control it.
- [ ] When would you choose a CTE over a view for encapsulating query logic?
- [ ] How do you prevent infinite recursion in a recursive CTE?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Subqueries](../queries/subqueries.md)
- [Window Functions](../queries/window_functions.md)
- [Query Optimization](../concepts/query_optimization.md)
