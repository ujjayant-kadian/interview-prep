# Normalization

## Overview

Database normalization is a systematic process of organizing a relational database to reduce data redundancy and improve data integrity. The process involves decomposing tables into smaller, well-structured relations that satisfy a series of increasingly strict normal forms. Each normal form builds on the previous one, addressing specific types of anomalies — insertion, update, and deletion anomalies — that arise from poorly structured schemas.

The normal forms progress from First Normal Form (1NF), which requires atomic column values and no repeating groups, through Second Normal Form (2NF), which eliminates partial dependencies on composite keys, to Third Normal Form (3NF), which removes transitive dependencies. Boyce-Codd Normal Form (BCNF) is a stricter version of 3NF that handles edge cases where a non-trivial functional dependency has a determinant that is not a superkey. Most practical database designs aim for 3NF or BCNF as a baseline.

Denormalization is the deliberate introduction of redundancy to improve read performance, often employed in data warehousing, reporting systems, and high-traffic applications where join operations become bottlenecks. The decision to denormalize requires careful analysis of query patterns, update frequency, and consistency requirements. Understanding both normalization and denormalization trade-offs is essential for designing schemas that balance integrity, performance, and maintainability.

## Key Concepts

### First Normal Form (1NF)

A relation is in 1NF if all columns contain only atomic (indivisible) values and there are no repeating groups or arrays. Each row must be uniquely identifiable, typically through a primary key. Violations include storing comma-separated values in a single column or having multiple columns for the same type of data (e.g., phone1, phone2, phone3).

### Second Normal Form (2NF)

A relation is in 2NF if it is in 1NF and every non-key attribute is fully functionally dependent on the entire primary key, not just a part of it. This is only relevant for tables with composite primary keys. Partial dependencies are resolved by decomposing the table so that attributes dependent on only part of the key are moved to a separate table.

### Third Normal Form (3NF)

A relation is in 3NF if it is in 2NF and no non-key attribute is transitively dependent on the primary key. A transitive dependency occurs when a non-key attribute depends on another non-key attribute, which in turn depends on the primary key. Removing transitive dependencies prevents update anomalies where changing one fact requires updating multiple rows.

### Boyce-Codd Normal Form (BCNF)

BCNF strengthens 3NF by requiring that for every non-trivial functional dependency X -> Y, X must be a superkey. BCNF handles cases where 3NF allows anomalies due to overlapping candidate keys. Decomposing into BCNF always preserves lossless joins but may not preserve all functional dependencies.

### Denormalization Trade-offs

Denormalization intentionally introduces redundancy to reduce the number of joins needed for common queries, improving read performance at the cost of increased storage, more complex update logic, and potential data inconsistency. Common techniques include adding derived columns, duplicating data across tables, and using materialized views. Denormalization is most appropriate for read-heavy workloads with infrequent writes.

## Best Practices

- Design schemas in at least 3NF to prevent update anomalies, then selectively denormalize based on measured query performance.
- Document all intentional denormalizations and the business reasons behind them to aid future maintenance.
- Use functional dependency analysis to systematically identify normalization violations rather than relying on intuition.
- Consider materialized views as an alternative to physical denormalization, providing precomputed results without altering base table structure.

## Common Interview Questions

- [ ] Explain the differences between 1NF, 2NF, 3NF, and BCNF with examples.
- [ ] What are the trade-offs between normalization and denormalization, and when would you choose each?
- [ ] Given a table with redundant data, walk through the normalization process to reach 3NF.
- [ ] How do functional dependencies relate to the normalization process?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Indexing](../concepts/indexing.md)
- [ACID Transactions](../concepts/acid_transactions.md)
