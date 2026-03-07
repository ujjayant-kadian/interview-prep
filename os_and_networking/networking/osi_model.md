# OSI Model

## Overview

The Open Systems Interconnection (OSI) model is a conceptual framework that standardizes network communication into seven distinct layers, each responsible for a specific aspect of data transmission. From bottom to top: the Physical layer deals with raw bit transmission over a medium; the Data Link layer handles frame-level communication and MAC addressing; the Network layer manages logical addressing and routing; the Transport layer provides end-to-end communication reliability; the Session layer manages connections and sessions; the Presentation layer handles data encoding and encryption; and the Application layer provides network services to end-user applications.

Encapsulation is the process by which each layer adds its own header (and sometimes trailer) to the data received from the layer above, creating a Protocol Data Unit (PDU) specific to that layer. Application data becomes segments at the Transport layer, packets at the Network layer, frames at the Data Link layer, and bits at the Physical layer. At the receiving end, each layer strips its header in reverse order (decapsulation), passing the payload up to the next layer.

While the OSI model is the standard teaching framework, the TCP/IP model used in practice consolidates seven layers into four: Network Access (combining Physical and Data Link), Internet (Network), Transport, and Application (combining Session, Presentation, and Application). Understanding both models and how they map to real protocols is essential for troubleshooting network issues, designing distributed systems, and answering networking interview questions.

## Key Concepts

### The Seven Layers

Layer 1 (Physical) defines electrical signals, connectors, and bit rates—Ethernet cables, fiber optics, and Wi-Fi radio. Layer 2 (Data Link) provides node-to-node delivery using MAC addresses, error detection (CRC), and flow control—Ethernet switches operate here. Layer 3 (Network) handles logical addressing (IP) and routing between networks—routers operate here. Layer 4 (Transport) provides end-to-end communication with TCP or UDP. Layer 5 (Session) manages sessions and synchronization. Layer 6 (Presentation) handles data format conversion, compression, and encryption. Layer 7 (Application) provides the interface to the user—HTTP, SMTP, DNS.

### Encapsulation and PDUs

As data flows down the stack, each layer wraps the upper layer's PDU with its own header. The Transport layer creates segments (TCP) or datagrams (UDP) by adding port numbers and sequence information. The Network layer creates packets by adding source and destination IP addresses. The Data Link layer creates frames by adding MAC addresses and a Frame Check Sequence trailer for error detection. This layered encapsulation enables each layer to function independently and allows intermediate devices to process only the relevant headers.

### TCP/IP Model Comparison

The TCP/IP model, developed for ARPANET, predates the OSI model and reflects how internet protocols actually work. Its Network Access layer merges Physical and Data Link, recognizing that the internet does not specify physical media. Its Internet layer corresponds to OSI Network. Its Transport layer matches OSI Transport. Its Application layer merges OSI Session, Presentation, and Application—protocols like TLS handle presentation concerns within the application layer. The TCP/IP model is more practical but less granular for discussing specific protocol responsibilities.

## Best Practices

- Use the OSI model as a troubleshooting framework—start at Layer 1 (physical connectivity) and work upward to isolate the faulty layer.
- Map real-world protocols to their OSI layers to build intuition: Ethernet (L2), IP (L3), TCP/UDP (L4), HTTP/TLS (L7/L6).
- Understand encapsulation overhead when designing systems—each layer's header adds bytes that reduce the effective payload (e.g., Ethernet MTU of 1500 bytes minus IP and TCP headers limits payload to ~1460 bytes).

## Common Interview Questions

- [ ] Name and describe each layer of the OSI model with an example protocol at each layer.
- [ ] Explain the encapsulation process as data moves from the Application layer to the Physical layer.
- [ ] What are the key differences between the OSI model and the TCP/IP model?
- [ ] At which OSI layer do switches and routers operate, and why?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [TCP vs UDP](../networking/tcp_vs_udp.md)
- [HTTP/HTTPS](../networking/http_https.md)
- [DNS](../networking/dns.md)
