# OS & Networking Fundamentals

## Operating Systems

### Processes & Threads
- **Process**: Independent execution unit with its own memory space
- **Thread**: Lightweight unit within a process sharing the same memory
- **Context switch**: Saving/restoring state when switching between processes/threads
- **Process states**: New -> Ready -> Running -> Waiting -> Terminated

### Memory Management
| Concept | Description |
|---------|-------------|
| Virtual memory | Abstraction giving each process its own address space |
| Paging | Fixed-size blocks (pages) mapped to physical frames |
| Segmentation | Variable-size segments (code, stack, heap) |
| Page replacement | LRU, FIFO, Optimal algorithms |
| Thrashing | Excessive paging causing performance collapse |

### CPU Scheduling
| Algorithm | Type | Description |
|-----------|------|-------------|
| FCFS | Non-preemptive | First come, first served |
| SJF | Non-preemptive | Shortest job first |
| SRTF | Preemptive | Shortest remaining time first |
| Round Robin | Preemptive | Fixed time quantum, cyclic |
| Priority | Either | Based on assigned priority |
| Multilevel Queue | Either | Multiple queues with different policies |

### File Systems
- Inodes, directory structure, file descriptors
- Journaling (ext4, NTFS)
- Disk scheduling: SCAN, C-SCAN, SSTF

### Deadlock
- **Conditions**: Mutual exclusion, hold & wait, no preemption, circular wait
- **Prevention**: Break one of the four conditions
- **Detection**: Resource allocation graph, cycle detection
- **Recovery**: Kill process, preempt resources

## Networking

### OSI Model (7 Layers)
| Layer | Name | Protocols / Concepts |
|-------|------|---------------------|
| 7 | Application | HTTP, FTP, DNS, SMTP |
| 6 | Presentation | SSL/TLS, encryption, compression |
| 5 | Session | Session management, RPC |
| 4 | Transport | TCP, UDP, ports |
| 3 | Network | IP, ICMP, routing |
| 2 | Data Link | Ethernet, MAC addresses, ARP |
| 1 | Physical | Cables, signals, bits |

### TCP vs UDP
| | TCP | UDP |
|---|---|---|
| Connection | Connection-oriented (3-way handshake) | Connectionless |
| Reliability | Guaranteed delivery, ordering | Best effort |
| Speed | Slower (overhead) | Faster |
| Use cases | HTTP, SSH, email | DNS, video streaming, gaming |

### HTTP
- **Methods**: GET, POST, PUT, DELETE, PATCH, HEAD, OPTIONS
- **Status codes**: 2xx (success), 3xx (redirect), 4xx (client error), 5xx (server error)
- **HTTP/1.1 vs HTTP/2 vs HTTP/3**: multiplexing, header compression, QUIC
- **HTTPS**: HTTP + TLS encryption

### DNS Resolution
1. Browser cache -> OS cache -> Resolver
2. Resolver -> Root server -> TLD server -> Authoritative server
3. IP address returned and cached

### Key Concepts
- **IP addressing**: IPv4/IPv6, subnets, CIDR notation
- **NAT**: Network Address Translation
- **Load balancing**: L4 (transport) vs L7 (application)
- **WebSockets**: Full-duplex communication over a single TCP connection
- **REST vs gRPC**: Text/JSON vs binary/protobuf

## Study Checklist

- [ ] Explain process vs thread with real examples
- [ ] Describe virtual memory and paging
- [ ] Compare CPU scheduling algorithms
- [ ] Explain deadlock conditions and prevention
- [ ] Walk through the OSI model layers
- [ ] Explain TCP 3-way handshake and teardown
- [ ] Describe DNS resolution end to end
- [ ] Explain HTTP status codes and methods
- [ ] Compare TCP vs UDP with use cases
