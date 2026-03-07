# Aggregations

## Overview

SQL aggregations collapse multiple rows into summary values using functions like COUNT, SUM, AVG, MIN, and MAX. The GROUP BY clause partitions rows into groups based on one or more columns, and aggregate functions compute a single value per group. HAVING filters groups after aggregation, analogous to how WHERE filters rows before aggregation. Aggregations are foundational to reporting, analytics, and data summarization in relational databases.

Advanced grouping operations extend basic GROUP BY to produce multiple levels of aggregation in a single query. ROLLUP generates subtotals and a grand total along a hierarchy of columns (e.g., year, quarter, month). CUBE generates subtotals for all possible combinations of the grouped columns. GROUPING SETS allows you to specify exactly which combinations of columns to group by, providing maximum flexibility without computing unnecessary combinations.

Understanding the logical order of SQL execution is critical when working with aggregations: FROM and JOIN execute first, then WHERE filters rows, then GROUP BY forms groups, then aggregate functions compute values, then HAVING filters groups, and finally SELECT and ORDER BY produce the output. This order explains why you cannot use aggregate functions in WHERE clauses (rows have not been grouped yet) and why aliases defined in SELECT are not available in HAVING in some databases.

## Key Concepts

### GROUP BY and HAVING

GROUP BY partitions the result set into groups where all rows share the same values in the grouped columns. Every column in the SELECT list must either appear in GROUP BY or be used inside an aggregate function. HAVING applies conditions to groups after aggregation, allowing you to filter out groups that do not meet criteria like minimum count or total value.

### ROLLUP

ROLLUP generates subtotals along a hierarchy of grouping columns, from the most detailed level to a grand total. GROUP BY ROLLUP(year, quarter, month) produces groups for (year, quarter, month), (year, quarter), (year), and (). It is particularly useful for reports that show data at multiple levels of granularity with subtotals.

### CUBE

CUBE generates subtotals for every possible combination of the specified grouping columns. GROUP BY CUBE(region, product) produces groups for (region, product), (region), (product), and (). This is more exhaustive than ROLLUP and is useful for multidimensional analysis where you need subtotals across all dimension combinations.

### GROUPING SETS

GROUPING SETS lets you specify the exact combinations of grouping columns you want, combining the flexibility of multiple GROUP BY queries into one. GROUP BY GROUPING SETS ((region, product), (region), ()) is equivalent to a UNION ALL of three separate GROUP BY queries. The GROUPING() function identifies which columns are aggregated in each row.

## Best Practices

- Use HAVING to filter aggregated results instead of wrapping the query in a subquery with a WHERE clause.
- Prefer GROUPING SETS over multiple UNION ALL queries for multi-level aggregations — it is more efficient and easier to maintain.
- Be aware of NULLs in aggregation: most aggregate functions ignore NULLs (except COUNT(*)), which can lead to unexpected results.
- Use FILTER (WHERE ...) syntax (PostgreSQL) or CASE expressions inside aggregates for conditional aggregation.

## Common Interview Questions

- [ ] What is the difference between WHERE and HAVING in a SQL query?
- [ ] Explain the difference between ROLLUP, CUBE, and GROUPING SETS with examples.
- [ ] How do aggregate functions handle NULL values?
- [ ] Write a query that shows total sales by region with subtotals and a grand total.

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Window Functions](../queries/window_functions.md)
- [Subqueries](../queries/subqueries.md)
- [CTEs](../queries/ctes.md)
