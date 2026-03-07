# Load Balancing

## Overview

A load balancer distributes incoming network traffic across a pool of backend servers to improve throughput, reduce latency, and ensure no single server becomes a bottleneck. Load balancers operate at different layers of the OSI model: Layer 4 (transport) balancers route TCP/UDP connections based on IP and port, while Layer 7 (application) balancers inspect HTTP headers, cookies, or URL paths to make smarter routing decisions such as sticky sessions and content-based routing.

Choosing the right load-balancing algorithm is critical. Round robin is the simplest, distributing requests sequentially. Least connections sends traffic to the server with the fewest active connections, which handles variable request durations well. Weighted variants let you account for heterogeneous hardware. Consistent hashing maps requests to servers in a way that minimises redistribution when servers are added or removed — essential for stateful workloads.

Health checks are the other essential ingredient. Active health checks periodically probe servers with HTTP pings or TCP handshakes, while passive checks monitor real traffic for error rates. Together they allow the balancer to remove unhealthy servers from the pool automatically and re-add them once they recover.

## Key Concepts

### L4 vs L7 Load Balancing

L4 balancers operate at the transport layer and route entire TCP connections without inspecting payloads, making them extremely fast and suitable for non-HTTP protocols. L7 balancers terminate HTTP connections and can inspect headers, cookies, and URI paths to make content-aware routing decisions. L7 enables features like A/B testing, canary deployments, and SSL termination at the balancer.

### Algorithms

Round robin distributes requests in order; weighted round robin assigns more traffic to more capable servers. Least connections routes to the server with the fewest active requests. IP hash uses the client IP to consistently map to the same server, providing session affinity without cookies. Consistent hashing minimises disruption when the server pool changes.

### Health Checks

Active health checks send periodic probes (HTTP GET to a /health endpoint, TCP connect, or custom script) and mark a server as unhealthy after a configurable number of failures. Passive health checks monitor live traffic and flag servers that return excessive 5xx errors or time out. Combining both approaches provides fast detection with low overhead.

### Global vs Local Load Balancing

Local load balancers distribute traffic within a single data centre. Global (GSLB) load balancers distribute traffic across multiple regions using DNS-based routing, anycast, or GeoDNS. This provides disaster recovery and latency-optimised routing by directing users to the nearest healthy data centre.

## Best Practices

- Use L7 load balancing for HTTP workloads to enable path-based routing and SSL termination.
- Implement both active and passive health checks with reasonable thresholds to avoid flapping.
- Enable connection draining so in-flight requests complete before a server is removed.
- Use consistent hashing for cache-layer load balancing to preserve cache hit rates during scaling.

## Common Interview Questions

- [ ] What is the difference between L4 and L7 load balancing, and when would you choose each?
- [ ] How does consistent hashing improve load balancing for stateful services?
- [ ] Describe how health checks prevent sending traffic to a failed server.
- [ ] How would you design a global load-balancing strategy for a multi-region application?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Consistent Hashing](../concepts/consistent_hashing.md)
- [CDN](../concepts/cdn.md)
- [Rate Limiting](../concepts/rate_limiting.md)
