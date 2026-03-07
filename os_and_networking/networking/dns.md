# DNS

## Overview

The Domain Name System (DNS) is a hierarchical, distributed naming system that translates human-readable domain names (like www.example.com) into IP addresses that machines use to route traffic. DNS is often called the phonebook of the internet and is critical infrastructure—virtually every internet communication begins with a DNS lookup. The system is designed for scalability and fault tolerance, distributing the global namespace across thousands of authoritative name servers organized in a tree structure.

The DNS resolution process involves multiple actors: the client's stub resolver sends queries to a recursive resolver (typically operated by the ISP or a public service like 8.8.8.8), which traverses the DNS hierarchy on the client's behalf. Starting at one of the 13 root server clusters, the recursive resolver queries top-level domain (TLD) servers (e.g., .com, .org), then authoritative servers for the specific domain, caching each response according to its Time-to-Live (TTL) value. Iterative queries return referrals to the next server, while recursive queries ask the server to fully resolve the name.

DNS records come in many types, each serving a specific purpose. A records map names to IPv4 addresses, AAAA records map to IPv6 addresses, CNAME records create aliases, MX records direct email routing, NS records delegate authority to name servers, TXT records store arbitrary text (used for SPF, DKIM, domain verification), and SOA records contain zone metadata. DNS caching at multiple levels (browser, OS resolver, recursive resolver) dramatically reduces latency and load on authoritative servers, but TTL management is crucial during DNS changes such as migrations.

## Key Concepts

### DNS Resolution Process

When a client requests www.example.com, the stub resolver checks its local cache, then queries the configured recursive resolver. The recursive resolver checks its cache, and on a miss, queries a root server which returns a referral to the .com TLD servers. The resolver queries a .com TLD server which returns a referral to example.com's authoritative name server. Finally, the authoritative server returns the IP address. The recursive resolver caches each response (root referral, TLD referral, final answer) according to its TTL, so subsequent queries resolve faster. The entire process typically completes in under 100 milliseconds.

### Record Types

A records (Address) map a domain to an IPv4 address—the most common record type. AAAA records do the same for IPv6. CNAME (Canonical Name) records alias one domain to another (e.g., www.example.com to example.com), but cannot coexist with other record types at the same name. MX (Mail Exchange) records specify mail servers with priorities for email routing. NS (Name Server) records delegate a zone to specific authoritative servers. TXT records store text strings used for email authentication (SPF, DKIM, DMARC), domain ownership verification, and other metadata.

### Caching and TTL

DNS caching occurs at every level: the browser caches recent lookups (typically for minutes), the OS resolver maintains a system-wide cache, and recursive resolvers cache responses for the duration specified by each record's TTL (Time-to-Live). Long TTLs reduce DNS traffic and latency but slow down propagation of changes. Short TTLs enable faster updates but increase query load on authoritative servers. A common migration strategy is to lower TTLs well in advance of a DNS change, make the change, verify propagation, then raise TTLs back to their normal values.

### Recursive vs. Iterative Queries

In a recursive query, the client asks the resolver to provide the final answer, and the resolver takes responsibility for following the chain of referrals. In an iterative query, the server responds with the best answer it has (which may be a referral to another server), and the querier must follow up. Stub resolvers typically send recursive queries to their configured recursive resolver. Recursive resolvers typically send iterative queries to authoritative servers. This separation of responsibilities distributes the work efficiently and enables caching at the recursive resolver layer.

## Best Practices

- Set appropriate TTLs based on how frequently records change—use shorter TTLs for records that may need rapid updates and longer TTLs for stable records.
- Use multiple authoritative name servers in different geographic locations for redundancy and lower latency.
- Lower TTLs before planned DNS migrations, then raise them after verifying the change has propagated.
- Implement DNSSEC to authenticate DNS responses and prevent cache poisoning and spoofing attacks.

## Common Interview Questions

- [ ] Walk through the complete DNS resolution process for a domain name, starting from the browser.
- [ ] What are the main DNS record types, and when would you use each one?
- [ ] Explain the difference between recursive and iterative DNS queries.
- [ ] How does DNS caching work, and what role does TTL play?
- [ ] What is DNS cache poisoning, and how can it be prevented?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [HTTP/HTTPS](../networking/http_https.md)
- [OSI Model](../networking/osi_model.md)
