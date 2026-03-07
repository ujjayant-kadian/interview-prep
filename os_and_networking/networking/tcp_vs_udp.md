# TCP vs UDP

## Overview

TCP (Transmission Control Protocol) and UDP (User Datagram Protocol) are the two primary transport-layer protocols in the TCP/IP suite, offering fundamentally different service models. TCP provides reliable, ordered, connection-oriented byte-stream delivery by establishing a connection via a three-way handshake, assigning sequence numbers to every byte, and requiring acknowledgments for each segment received. UDP provides unreliable, unordered, connectionless datagram delivery with minimal overhead—no handshake, no sequence numbers, no acknowledgments.

TCP's reliability mechanisms include flow control (sliding window protocol where the receiver advertises its available buffer size), congestion control (algorithms like slow start, congestion avoidance, fast retransmit, and fast recovery that adapt the sending rate to network conditions), and retransmission of lost segments detected via timeouts or duplicate acknowledgments. These mechanisms make TCP ideal for applications requiring complete, ordered data delivery such as web browsing, file transfer, and email.

UDP's simplicity and low overhead make it the protocol of choice for latency-sensitive applications where occasional packet loss is acceptable: real-time gaming, voice and video streaming, DNS queries, and IoT telemetry. Applications using UDP often implement their own reliability mechanisms tailored to their specific needs—for example, QUIC (the protocol underlying HTTP/3) builds reliable, multiplexed streams on top of UDP to avoid TCP's head-of-line blocking problem.

## Key Concepts

### Three-Way Handshake

TCP connection establishment uses a three-message exchange: the client sends a SYN segment with an initial sequence number (ISN), the server responds with SYN-ACK containing its own ISN and acknowledging the client's ISN+1, and the client completes the handshake with an ACK. This exchange synchronizes sequence numbers and establishes connection state at both endpoints. Connection teardown uses a four-way handshake (FIN, ACK, FIN, ACK) to gracefully close each direction of the full-duplex connection. The TIME_WAIT state after closing ensures delayed segments are not misinterpreted by a new connection using the same port pair.

### Flow Control and Congestion Control

Flow control prevents a fast sender from overwhelming a slow receiver by using a receive window (rwnd) that the receiver advertises in each ACK. The sender limits its unacknowledged data to min(cwnd, rwnd). Congestion control prevents the sender from overwhelming the network. Slow start exponentially grows the congestion window (cwnd) until a loss occurs or the slow-start threshold is reached, then congestion avoidance grows cwnd linearly. Fast retransmit detects loss via three duplicate ACKs (without waiting for timeout), and fast recovery avoids resetting cwnd to 1, instead halving it for faster recovery.

### Reliability Mechanisms

TCP ensures reliable delivery through sequence numbers (tracking every byte sent), cumulative acknowledgments (indicating the next expected byte), checksums (detecting corruption), and retransmission timers (exponentially backed off). Selective Acknowledgment (SACK) extends the basic cumulative scheme by allowing the receiver to report non-contiguous blocks of received data, enabling the sender to retransmit only truly lost segments rather than everything after the gap. These mechanisms combine to guarantee that data arrives complete, in order, and uncorrupted.

### UDP Use Cases

UDP adds only an 8-byte header (source port, destination port, length, checksum) to IP datagrams, offering minimal latency and no connection state overhead. DNS uses UDP for its query-response pattern because establishing a TCP connection for a single small query would be wasteful (though DNS over TCP is used for large responses and zone transfers). Real-time media streaming tolerates occasional packet loss but cannot tolerate TCP's retransmission delays. Online gaming sends frequent small state updates where the latest state supersedes any lost packet. QUIC demonstrates that sophisticated reliability can be built atop UDP when TCP's semantics are insufficient.

## Best Practices

- Choose TCP for any application requiring reliable, ordered data delivery (web, file transfer, database replication).
- Choose UDP when low latency matters more than guaranteed delivery, and implement application-level reliability if needed.
- Understand TCP congestion control behavior when debugging performance issues—bandwidth may be limited by cwnd rather than the network link.
- Monitor TIME_WAIT socket counts on high-traffic servers, as excessive TIME_WAIT states can exhaust ephemeral ports.

## Common Interview Questions

- [ ] Walk through the TCP three-way handshake and explain the purpose of each message.
- [ ] Explain the difference between flow control and congestion control in TCP.
- [ ] Why would an application choose UDP over TCP? Give specific examples.
- [ ] What is head-of-line blocking in TCP, and how does QUIC (over UDP) solve it?
- [ ] How does TCP detect and handle packet loss?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [OSI Model](../networking/osi_model.md)
- [HTTP/HTTPS](../networking/http_https.md)
- [REST vs gRPC](../networking/rest_vs_grpc.md)
