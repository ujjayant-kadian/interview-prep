# Database & SQL

## Key Concepts

### Normalization
| Normal Form | Rule |
|-------------|------|
| 1NF | Atomic values, no repeating groups |
| 2NF | 1NF + no partial dependencies (all non-key columns depend on the full primary key) |
| 3NF | 2NF + no transitive dependencies |
| BCNF | Every determinant is a candidate key |

### Indexing
- **B-Tree index**: Default for most databases, good for range queries and equality
- **Hash index**: O(1) lookups, equality only
- **Composite index**: Multi-column, order matters (leftmost prefix rule)
- **Covering index**: Index contains all columns needed by the query

### Transactions & ACID
| Property | Meaning |
|----------|---------|
| Atomicity | All or nothing |
| Consistency | DB moves from one valid state to another |
| Isolation | Concurrent transactions don't interfere |
| Durability | Committed data survives crashes |

### Isolation Levels
| Level | Dirty Read | Non-Repeatable Read | Phantom Read |
|-------|-----------|---------------------|--------------|
| Read Uncommitted | Yes | Yes | Yes |
| Read Committed | No | Yes | Yes |
| Repeatable Read | No | No | Yes |
| Serializable | No | No | No |

### SQL vs NoSQL
| | SQL (Relational) | NoSQL |
|---|---|---|
| Schema | Fixed schema | Flexible / schema-less |
| Scaling | Vertical (scale up) | Horizontal (scale out) |
| Joins | Native support | Application-level |
| Use cases | Structured data, complex queries | High write throughput, flexible schemas, large scale |
| Examples | PostgreSQL, MySQL | MongoDB, Cassandra, DynamoDB, Redis |

## Practice Queries (`queries/`)

Put SQL practice files here. Suggested topics:

- [ ] Basic SELECT, WHERE, ORDER BY, LIMIT
- [ ] JOINs (INNER, LEFT, RIGHT, FULL, CROSS, SELF)
- [ ] GROUP BY, HAVING, aggregate functions
- [ ] Subqueries and CTEs (WITH clause)
- [ ] Window functions (ROW_NUMBER, RANK, LAG, LEAD, SUM OVER)
- [ ] UNION, INTERSECT, EXCEPT
- [ ] INSERT, UPDATE, DELETE with conditions
- [ ] CREATE TABLE, ALTER TABLE, constraints
- [ ] Indexes: CREATE INDEX, EXPLAIN query plans

## Study Checklist

- [ ] Explain normalization through BCNF with examples
- [ ] Write complex JOINs and subqueries
- [ ] Use window functions fluently
- [ ] Understand and choose appropriate indexes
- [ ] Explain ACID and isolation levels
- [ ] Compare SQL vs NoSQL with trade-offs
- [ ] Know when to denormalize and why
