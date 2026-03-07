# Microservices vs Monolith

## Overview

A monolithic architecture packages all application logic — UI, business rules, data access — into a single deployable unit. It is simple to develop, test, and deploy at small scale, but as the codebase and team grow, a monolith becomes harder to scale independently, deploy frequently, and reason about. A microservices architecture decomposes the application into small, independently deployable services, each owning its own data and communicating via APIs or events.

Microservices offer benefits like independent deployment (deploy one service without redeploying the whole system), technology diversity (each service can use the best language/database for its job), and fine-grained scaling (scale only the services under load). However, they introduce significant operational complexity: distributed tracing, service discovery, network latency between services, data consistency across service boundaries, and the need for an API gateway.

Key patterns in microservices include the API gateway (single entry point that routes, authenticates, and rate-limits), the saga pattern (managing distributed transactions across services), the circuit breaker (preventing cascading failures), and service discovery (allowing services to find each other dynamically). Choosing between monolith and microservices depends on team size, deployment frequency, and domain complexity.

## Key Concepts

### Service Discovery

In a microservices environment, services are dynamically scaled and their network locations change frequently. Service discovery allows services to find each other by name rather than hardcoded IP addresses. Client-side discovery (the client queries a registry like Consul or Eureka) and server-side discovery (a load balancer queries the registry) are the two main approaches. Kubernetes provides built-in service discovery via DNS and kube-proxy.

### API Gateway

An API gateway is a single entry point for all client requests. It handles cross-cutting concerns like authentication, rate limiting, SSL termination, request routing, and response aggregation. Popular implementations include Kong, AWS API Gateway, and Envoy. Without a gateway, each service must implement these concerns independently, leading to duplication and inconsistency.

### Saga Pattern

Distributed transactions across microservices cannot use traditional two-phase commit efficiently. The saga pattern breaks a transaction into a sequence of local transactions, each with a compensating action for rollback. Choreography-based sagas use events to coordinate steps; orchestration-based sagas use a central coordinator. Orchestration is easier to reason about; choreography is more loosely coupled.

### Circuit Breaker

A circuit breaker wraps calls to downstream services and monitors for failures. When the failure rate exceeds a threshold, the circuit opens and requests fail immediately with a fallback response, preventing cascading failures and giving the downstream service time to recover. After a timeout, the circuit enters a half-open state, allowing a few test requests to determine if the service has recovered.

### Data Ownership

Each microservice should own its data and expose it only through its API — the database-per-service pattern. This prevents tight coupling through shared databases and allows each service to choose the storage technology best suited to its workload. The trade-off is that cross-service queries become harder and require API composition or event-driven data replication (CQRS).

## Best Practices

- Start with a modular monolith and extract microservices only when clear boundaries and scaling needs emerge.
- Use an API gateway to centralise authentication, rate limiting, and routing.
- Implement circuit breakers and retries with exponential backoff for all inter-service calls.
- Adopt the database-per-service pattern to enforce loose coupling.
- Invest in observability (distributed tracing, centralised logging, metrics) before splitting into microservices.

## Common Interview Questions

- [ ] When would you choose a monolithic architecture over microservices?
- [ ] How does the saga pattern handle distributed transactions?
- [ ] What is a circuit breaker and how does it prevent cascading failures?
- [ ] How do you handle data consistency across microservice boundaries?
- [ ] Describe the role of an API gateway in a microservices architecture.

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Message Queues](../concepts/message_queues.md)
- [Load Balancing](../concepts/load_balancing.md)
- [Rate Limiting](../concepts/rate_limiting.md)
