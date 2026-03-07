# Subqueries

## Overview

Subqueries (also called nested queries or inner queries) are SQL queries embedded within another query. They can appear in SELECT, FROM, WHERE, and HAVING clauses, enabling complex data retrieval that would be difficult or impossible with a single-level query. Subqueries provide modularity by breaking complex logic into smaller, composable pieces, though CTEs often provide a more readable alternative for complex cases.

Non-correlated subqueries are independent of the outer query and execute once, with their result used by the outer query. Correlated subqueries reference columns from the outer query and execute once for each row processed by the outer query, which can be expensive but is sometimes necessary for row-by-row comparisons. The EXISTS operator tests whether a subquery returns any rows and is often more efficient than IN for checking existence, especially with large datasets, because it can short-circuit after finding the first match.

Scalar subqueries return a single value and can be used anywhere a scalar expression is expected, such as in SELECT lists or WHERE comparisons. Derived tables (subqueries in the FROM clause) create temporary result sets that the outer query can join or filter against. Understanding when to use subqueries versus joins versus CTEs, and how the optimizer handles each, is key to writing both correct and performant SQL.

## Key Concepts

### Correlated vs Non-Correlated

A non-correlated subquery is independent and can be executed once, with its result reused by the outer query. A correlated subquery references columns from the outer query, making it dependent on the outer query's current row. The database conceptually re-executes the correlated subquery for each outer row, though optimizers may transform it into a join internally.

### EXISTS vs IN

EXISTS returns true if the subquery produces any rows and stops scanning as soon as it finds a match, making it efficient for existence checks on large tables. IN compares a value against a list of values returned by the subquery. For large result sets, EXISTS typically outperforms IN because it short-circuits. However, modern optimizers often transform one into the other when it is advantageous.

### Scalar Subqueries

A scalar subquery returns exactly one row and one column, producing a single value. It can be used in SELECT lists, WHERE conditions, or anywhere a single value is expected. If a scalar subquery returns more than one row, the database raises an error. Scalar subqueries are useful for computing per-row values that depend on aggregated data from another table.

### Derived Tables

A derived table is a subquery in the FROM clause that produces a temporary result set the outer query treats as a regular table. Derived tables must be aliased and can be joined with other tables. They are useful for pre-filtering or pre-aggregating data before the main query logic is applied, though CTEs often provide the same functionality with better readability.

## Best Practices

- Prefer EXISTS over IN when checking for the existence of related rows in large tables for better short-circuit performance.
- Consider replacing correlated subqueries with JOINs when possible, as joins often allow the optimizer more flexibility.
- Use CTEs instead of deeply nested subqueries to improve readability and maintainability.
- Ensure scalar subqueries are guaranteed to return at most one row to avoid runtime errors.
- Use EXPLAIN to compare the execution plans of equivalent subquery and join formulations.

## Common Interview Questions

- [ ] What is the difference between a correlated and a non-correlated subquery?
- [ ] When would you use EXISTS instead of IN, and why?
- [ ] Rewrite a correlated subquery as a JOIN and explain the performance implications.
- [ ] What is a derived table, and how does it differ from a CTE?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [CTEs](../queries/ctes.md)
- [SQL Joins](../concepts/joins.md)
- [Window Functions](../queries/window_functions.md)
