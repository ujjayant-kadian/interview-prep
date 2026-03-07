# Window Functions

## Overview

Window functions perform calculations across a set of rows that are related to the current row, without collapsing the result set as GROUP BY does. Each row retains its identity while gaining access to aggregated or positional information from a defined window of rows. Window functions are one of the most powerful features in SQL, enabling complex analytical queries that would otherwise require multiple self-joins or subqueries.

The OVER clause defines the window for each function, specifying how rows are partitioned (PARTITION BY) and ordered (ORDER BY). Ranking functions like ROW_NUMBER, RANK, and DENSE_RANK assign sequential numbers to rows within each partition, differing in how they handle ties. Navigation functions like LAG and LEAD access values from preceding or following rows without a self-join. NTILE distributes rows into a specified number of approximately equal groups.

Window functions also support frame specifications (ROWS BETWEEN or RANGE BETWEEN) that define a sliding window relative to the current row. This enables running totals, moving averages, cumulative sums, and other calculations that depend on a window of surrounding rows. Frame specifications can reference UNBOUNDED PRECEDING, N PRECEDING, CURRENT ROW, N FOLLOWING, and UNBOUNDED FOLLOWING, providing fine-grained control over the calculation window.

## Key Concepts

### ROW_NUMBER, RANK, DENSE_RANK

ROW_NUMBER assigns a unique sequential integer to each row within a partition, with no gaps. RANK assigns the same number to tied rows but leaves gaps (e.g., 1, 2, 2, 4). DENSE_RANK also handles ties but without gaps (e.g., 1, 2, 2, 3). These functions are commonly used for pagination, deduplication (selecting the first row per group), and top-N queries.

### LAG and LEAD

LAG(column, offset, default) accesses a column value from a row that precedes the current row by the specified offset within the partition. LEAD does the same for following rows. These functions are invaluable for calculating differences between consecutive rows, such as day-over-day changes, session durations, or inter-event intervals, without self-joins.

### NTILE

NTILE(n) distributes the rows in an ordered partition into n approximately equal groups, assigning each row a bucket number from 1 to n. It is useful for creating percentiles, quartiles, or deciles. If the number of rows is not evenly divisible by n, earlier buckets receive one extra row.

### Running Totals and Moving Averages

By combining aggregate functions (SUM, AVG, COUNT) with window frame specifications, you can compute running totals (SUM with ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW), moving averages (AVG with ROWS BETWEEN N PRECEDING AND CURRENT ROW), and other sliding window calculations. These patterns are essential for time-series analysis, financial reporting, and trend detection.

## Best Practices

- Use ROW_NUMBER with a CTE or subquery for reliable pagination and deduplication instead of LIMIT/OFFSET.
- Specify explicit frame clauses (ROWS BETWEEN) when using aggregate window functions to avoid unexpected default behavior.
- Partition window functions by the appropriate grouping column to prevent calculations spanning unrelated groups.
- Prefer LAG/LEAD over self-joins for row-to-row comparisons — they are more readable and typically more efficient.

## Common Interview Questions

- [ ] What is the difference between ROW_NUMBER, RANK, and DENSE_RANK?
- [ ] Write a query to find the second-highest salary in each department using a window function.
- [ ] How would you compute a 7-day moving average of daily sales using window functions?
- [ ] Explain the difference between ROWS and RANGE in a window frame specification.

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Aggregations](../queries/aggregations.md)
- [CTEs](../queries/ctes.md)
- [Query Optimization](../concepts/query_optimization.md)
