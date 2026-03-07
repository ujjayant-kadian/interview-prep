# Elastic Load Balancing

## Overview

Elastic Load Balancing (ELB) automatically distributes incoming application traffic across multiple targets — EC2 instances, containers, IP addresses, and Lambda functions — in one or more Availability Zones. It increases the fault tolerance of your application by detecting unhealthy targets and routing traffic only to healthy ones. ELB scales automatically to handle incoming traffic and integrates with Auto Scaling, ACM (for SSL), and WAF (for web application security).

AWS offers three types of load balancers. The Application Load Balancer (ALB) operates at Layer 7 (HTTP/HTTPS) and provides advanced request routing based on URL path, host header, query strings, and HTTP methods. It supports WebSockets, HTTP/2, gRPC, and server-side TLS termination. The Network Load Balancer (NLB) operates at Layer 4 (TCP/UDP/TLS) and is designed for ultra-high performance — it can handle millions of requests per second with ultra-low latency. NLB also provides a static IP per AZ and supports Elastic IP association.

Both ALB and NLB use target groups to route requests to registered targets. Health checks verify target availability at configurable intervals. Sticky sessions (session affinity) can bind a user's requests to a specific target for the duration of a session, useful for stateful applications. The Classic Load Balancer (CLB) is the legacy option that operates at both Layer 4 and Layer 7 but lacks the advanced features of ALB and NLB — new applications should use ALB or NLB.

## Key Concepts

### Application Load Balancer (ALB) - Layer 7

ALB operates at the HTTP/HTTPS layer, inspecting request content to make routing decisions. It supports path-based routing (e.g., /api/* to one target group, /static/* to another), host-based routing (different domains to different targets), and query-string/header-based routing. ALB terminates TLS connections and can use ACM certificates. It supports authentication via Cognito or OIDC providers. ALB is the default choice for web applications, microservices, and containerized workloads.

### Network Load Balancer (NLB) - Layer 4

NLB operates at the TCP/UDP layer and is designed for extreme performance. It can handle millions of connections per second with sub-millisecond latency. NLB preserves the source IP address (unlike ALB, which sees the ALB's IP and adds X-Forwarded-For). Each NLB gets a static IP per AZ and can use Elastic IPs, making it suitable for applications that need whitelisting by IP. NLB is ideal for TCP-based workloads, real-time gaming, IoT, and as a frontend for API Gateway private integrations.

### Target Groups

A target group routes requests to one or more registered targets using a specified protocol and port. Targets can be EC2 instances, IP addresses, Lambda functions (ALB only), or other ALBs. Each target group has health check settings that determine whether a target is healthy and should receive traffic. ALB and NLB can route to multiple target groups with weighted routing, enabling blue/green and canary deployments.

### Health Checks

Health checks are periodic requests sent to targets to verify availability. Configuration includes the protocol (HTTP, HTTPS, TCP), path (for HTTP/HTTPS), port, interval (seconds between checks), timeout, healthy/unhealthy threshold (number of consecutive successes or failures to change state), and success codes (for HTTP). Unhealthy targets stop receiving traffic until they pass health checks again. For ECS tasks behind an ALB, the health check should hit a lightweight endpoint to minimize resource consumption.

### Sticky Sessions

Sticky sessions (session affinity) route requests from the same client to the same target. ALB uses application-based cookies (AWSALBAPP/custom cookie name) or duration-based cookies (AWSALB). NLB provides sticky sessions based on source IP. Sticky sessions are useful for stateful applications that store session data locally, but they can cause uneven load distribution. The preferred approach is to make applications stateless by storing session data in ElastiCache or DynamoDB.

## Best Practices

- Use ALB for HTTP/HTTPS workloads that need content-based routing; use NLB for TCP/UDP workloads that need extreme performance.
- Enable cross-zone load balancing to distribute traffic evenly across targets in all AZs.
- Configure health checks with appropriate intervals and thresholds to balance between rapid detection and stability.
- Use connection draining (deregistration delay) to allow in-flight requests to complete before removing targets.

## Common Interview Questions

- [ ] What are the differences between ALB and NLB? When would you choose one over the other?
- [ ] How do health checks work in ELB? What happens when a target becomes unhealthy?
- [ ] Explain how ALB path-based and host-based routing work. Give an example architecture.
- [ ] What are sticky sessions? When are they useful and what are the downsides?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [EC2](../compute/ec2.md)
- [ECS](../compute/ecs.md)
- [Auto Scaling](../compute/auto_scaling.md)
- [VPC & Networking](../core_concepts/vpc_networking.md)
