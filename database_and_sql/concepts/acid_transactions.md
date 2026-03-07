# ACID Transactions

## Overview

ACID is an acronym for Atomicity, Consistency, Isolation, and Durability — four properties that guarantee reliable processing of database transactions. These properties ensure that transactions are processed correctly even in the face of system failures, power outages, and concurrent access by multiple users. ACID compliance is a defining characteristic of relational database management systems and is critical for applications that require strong data integrity guarantees.

Atomicity ensures that all operations within a transaction are treated as a single unit — either all succeed or all are rolled back. Consistency ensures that a transaction brings the database from one valid state to another, maintaining all defined rules and constraints. Durability guarantees that once a transaction is committed, its effects persist even after a system crash, typically achieved through write-ahead logging (WAL).

Isolation is the most nuanced ACID property, with multiple levels that trade off correctness against performance. Read Uncommitted allows dirty reads, Read Committed prevents dirty reads, Repeatable Read prevents non-repeatable reads, and Serializable provides full isolation as if transactions executed serially. Most databases default to Read Committed, and choosing the right isolation level is one of the most important decisions in database application design.

## Key Concepts

### Atomicity

Atomicity guarantees that a transaction is an indivisible unit of work. If any statement within a transaction fails, all previous statements in that transaction are rolled back, leaving the database unchanged. This is typically implemented using undo logs (rollback segments) that record the original values of modified data, allowing the database to reverse changes if the transaction does not complete successfully.

### Consistency

Consistency ensures that transactions respect all database constraints, including primary keys, foreign keys, unique constraints, check constraints, and triggers. A transaction that would violate any constraint is rolled back. Consistency is partly enforced by the database engine and partly by application-level logic that maintains business rules.

### Isolation Levels

Isolation levels control how much transactions can see of each other's uncommitted or recently committed changes. Read Uncommitted allows seeing uncommitted data (dirty reads). Read Committed only sees committed data. Repeatable Read ensures that re-reading the same row yields the same result within a transaction. Serializable provides the strongest guarantee, ensuring that concurrent transactions produce the same result as some serial execution order, typically using locks or MVCC with serialization conflict detection.

### Durability

Durability guarantees that once a transaction commits, its changes survive any subsequent failures. Databases achieve this through write-ahead logging (WAL), where changes are written to a persistent log before being applied to the data files. Upon recovery, the database replays the WAL to restore committed transactions and undo incomplete ones.

### Phenomena: Dirty Reads, Non-Repeatable Reads, Phantom Reads

Dirty reads occur when a transaction reads data written by an uncommitted transaction. Non-repeatable reads happen when a transaction re-reads a row and finds it changed by another committed transaction. Phantom reads occur when a transaction re-executes a range query and finds new rows inserted by another committed transaction. Higher isolation levels prevent more of these phenomena but reduce concurrency.

## Best Practices

- Use the lowest isolation level that still provides correct behavior for your application to maximize concurrency.
- Keep transactions short to reduce lock contention and the risk of deadlocks.
- Understand your database's default isolation level — PostgreSQL defaults to Read Committed, MySQL InnoDB to Repeatable Read.
- Use explicit transaction boundaries (BEGIN/COMMIT/ROLLBACK) rather than relying on autocommit for multi-statement operations.

## Common Interview Questions

- [ ] Explain each of the ACID properties with real-world examples.
- [ ] What are the four SQL isolation levels, and what anomalies does each prevent?
- [ ] How does write-ahead logging ensure durability?
- [ ] When would you choose Serializable isolation over Read Committed, and what are the performance implications?
- [ ] Explain the difference between dirty reads, non-repeatable reads, and phantom reads.

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Normalization](../concepts/normalization.md)
- [Query Optimization](../concepts/query_optimization.md)
- [SQL Joins](../concepts/joins.md)
