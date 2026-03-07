# HTTP/HTTPS

## Overview

HTTP (Hypertext Transfer Protocol) is the foundation of data communication on the World Wide Web, defining a request-response protocol between clients and servers. Each HTTP request specifies a method (GET, POST, PUT, DELETE, PATCH, etc.), a target resource URI, headers containing metadata, and an optional body. Servers respond with a status code (1xx informational, 2xx success, 3xx redirection, 4xx client error, 5xx server error), response headers, and a body. HTTP is stateless—each request is independent, with state management handled through cookies, sessions, or tokens.

HTTPS wraps HTTP inside a TLS (Transport Layer Security) connection, providing encryption, integrity, and authentication. The TLS handshake negotiates a cipher suite, verifies the server's identity via X.509 certificates, and establishes symmetric encryption keys using asymmetric key exchange (typically ECDHE). TLS 1.3 reduces the handshake to one round trip (from two in TLS 1.2), and supports 0-RTT resumption for repeat connections at the cost of some replay vulnerability.

HTTP has evolved significantly: HTTP/1.1 introduced persistent connections and chunked transfer encoding but still suffers from head-of-line blocking. HTTP/2 uses binary framing, multiplexes multiple streams over a single TCP connection, supports header compression (HPACK), and enables server push. HTTP/3 replaces TCP with QUIC (over UDP), eliminating TCP-level head-of-line blocking and reducing connection establishment latency. Understanding these protocol versions and their trade-offs is essential for web performance optimization and systems design.

## Key Concepts

### HTTP Methods and Status Codes

GET retrieves a resource and should be idempotent and safe (no side effects). POST submits data for processing (creation, form submission) and is neither safe nor idempotent. PUT replaces a resource entirely and is idempotent. PATCH partially updates a resource. DELETE removes a resource and is idempotent. Status codes communicate the outcome: 200 OK, 201 Created, 204 No Content, 301/302 redirects, 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 429 Too Many Requests, 500 Internal Server Error, 502 Bad Gateway, 503 Service Unavailable.

### Headers, Cookies, and Sessions

HTTP headers carry metadata about the request or response: Content-Type specifies the media type, Authorization carries credentials, Cache-Control directs caching behavior, and Accept-Encoding negotiates compression. Cookies are key-value pairs set by the server via Set-Cookie and sent back by the client on subsequent requests, enabling stateful sessions on top of the stateless HTTP protocol. Session IDs stored in cookies reference server-side session state, while JWTs (JSON Web Tokens) encode session data directly in the token, trading server-side storage for increased token size.

### HTTP/2 and HTTP/3

HTTP/2's binary framing layer divides communication into streams, messages, and frames, enabling full multiplexing over a single TCP connection—eliminating HTTP/1.1's head-of-line blocking at the application layer. HPACK compresses headers using a static table, dynamic table, and Huffman coding. Server push allows the server to proactively send resources the client will need. HTTP/3 uses QUIC, which provides independent stream multiplexing at the transport layer (packet loss on one stream does not block others), built-in TLS 1.3 encryption, connection migration via connection IDs (surviving IP address changes), and faster connection establishment.

### TLS Handshake

In TLS 1.2, the handshake requires two round trips: ClientHello (supported ciphers, random), ServerHello (chosen cipher, certificate, random), key exchange, and Finished messages. TLS 1.3 reduces this to one round trip by combining key exchange with ClientHello. The client sends supported key shares in the first message, the server responds with its key share and encrypted extensions, and both sides derive the session keys. Certificate verification uses a chain of trust: the server's certificate is signed by a Certificate Authority (CA) whose root certificate the client trusts.

## Best Practices

- Always use HTTPS in production—TLS protects data in transit and is required by modern browsers for features like HTTP/2 and service workers.
- Use appropriate HTTP methods and status codes to build clear, standards-compliant APIs that clients and intermediaries can understand.
- Enable HTTP/2 on your server to benefit from multiplexing and header compression without changing application code.
- Implement proper cache headers (Cache-Control, ETag, Last-Modified) to reduce latency and server load.
- Set secure cookie attributes (HttpOnly, Secure, SameSite) to mitigate XSS and CSRF vulnerabilities.

## Common Interview Questions

- [ ] Explain the difference between HTTP/1.1, HTTP/2, and HTTP/3—what problems does each version solve?
- [ ] Walk through the TLS handshake process and explain how encryption keys are established.
- [ ] What is the difference between cookies and JWTs for session management? What are the trade-offs?
- [ ] Explain idempotency in the context of HTTP methods—which methods are idempotent and why does it matter?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [TCP vs UDP](../networking/tcp_vs_udp.md)
- [REST vs gRPC](../networking/rest_vs_grpc.md)
- [DNS](../networking/dns.md)
