# REST vs gRPC

## Overview

REST (Representational State Transfer) and gRPC (Google Remote Procedure Call) are two dominant paradigms for building APIs and enabling communication between services. REST is an architectural style that uses standard HTTP methods on resource-oriented URLs, typically exchanging data as JSON. It leverages the existing web infrastructure—caches, proxies, load balancers—and is human-readable, making it the default choice for public APIs and web applications.

gRPC uses HTTP/2 as its transport and Protocol Buffers (protobuf) as its interface definition language and serialization format. Services are defined in .proto files that specify methods, request types, and response types, from which client and server code is generated in multiple languages. Protobuf's binary encoding is significantly more compact and faster to serialize/deserialize than JSON, and HTTP/2 enables multiplexed streams, header compression, and four communication patterns: unary (request-response), server streaming, client streaming, and bidirectional streaming.

The choice between REST and gRPC depends on the use case. REST excels for external-facing APIs where broad client compatibility, human readability, and tooling support matter. gRPC excels for internal microservice communication where performance, type safety, and streaming are priorities. Many organizations use gRPC internally between services and expose REST APIs at the edge via an API gateway that translates between the two. Understanding both paradigms and their trade-offs is essential for systems design discussions.

## Key Concepts

### REST Principles

REST is resource-oriented: each URL represents a resource (e.g., /users/123), and standard HTTP methods define operations (GET to read, POST to create, PUT to replace, DELETE to remove). REST APIs should be stateless (each request contains all information needed to process it), support caching (via HTTP cache headers), and use hypermedia links (HATEOAS) to guide clients through available actions. JSON is the dominant serialization format due to its human readability and universal language support, though it is verbose and slower to parse than binary formats.

### gRPC and Protocol Buffers

gRPC defines services and message types in .proto files using Protocol Buffers' IDL. The protobuf compiler (protoc) generates strongly-typed client stubs and server interfaces in languages like Go, Java, Python, and C++. Messages are serialized to a compact binary format that is 3-10x smaller than JSON and faster to encode/decode. gRPC leverages HTTP/2 for transport, providing multiplexed streams over a single connection, flow control, and header compression. Built-in features include deadlines, cancellation propagation, interceptors (middleware), and health checking.

### Streaming Patterns

gRPC supports four communication patterns. Unary RPCs are simple request-response, analogous to a REST call. Server streaming sends a single request and receives a stream of responses—useful for real-time feeds or pagination. Client streaming sends a stream of requests and receives a single response—useful for file uploads or batch processing. Bidirectional streaming allows both sides to send and receive simultaneously—useful for chat applications, collaborative editing, or real-time monitoring dashboards. REST has no native streaming support (WebSockets and SSE are separate protocols).

### When to Use Each

Choose REST when building public APIs that need broad client compatibility (browsers, mobile apps, third-party integrators), when human readability of requests and responses aids debugging, and when leveraging HTTP caching infrastructure is important. Choose gRPC for internal microservice communication where latency and bandwidth efficiency matter, when strong typing and code generation reduce integration errors, and when streaming communication is needed. A common hybrid approach uses gRPC between backend services and an API gateway that translates to REST for external clients using gRPC-Gateway or similar tools.

## Best Practices

- Design REST APIs around resources and use standard HTTP semantics—clients and intermediaries rely on these conventions.
- Use gRPC for performance-critical internal service communication and invest in the .proto schema as a contract between teams.
- Version your APIs explicitly (URL path for REST, package versioning for protobuf) to enable backward-compatible evolution.
- Implement an API gateway pattern when exposing gRPC services to external REST clients, translating between protocols at the edge.
- Use gRPC deadlines and cancellation propagation to prevent resource leaks from abandoned requests in distributed systems.

## Common Interview Questions

- [ ] Compare REST and gRPC—what are the key differences in architecture, serialization, and communication patterns?
- [ ] When would you choose gRPC over REST for a microservices architecture?
- [ ] Explain the four gRPC streaming patterns and give a use case for each.
- [ ] How does Protocol Buffers serialization compare to JSON in terms of performance and usability?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [HTTP/HTTPS](../networking/http_https.md)
- [TCP vs UDP](../networking/tcp_vs_udp.md)
- [OSI Model](../networking/osi_model.md)
