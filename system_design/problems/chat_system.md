# Chat / Messaging System

## Overview

Design a real-time messaging system like WhatsApp, Slack, or Facebook Messenger supporting one-on-one chats, group chats, online presence indicators, message delivery receipts (sent, delivered, read), and multimedia sharing. The system must handle millions of concurrent WebSocket connections, deliver messages in real-time with low latency, and persist chat history for offline retrieval.

Key challenges include maintaining persistent connections at scale (WebSocket or long polling), ordering messages correctly across distributed servers, handling offline users (store-and-forward), and synchronising state across multiple devices for the same user.

## Key Concepts

### WebSocket Connections

WebSockets provide full-duplex, persistent connections between the client and server, enabling real-time message delivery without polling. Each user maintains a WebSocket connection to a chat server. A connection manager tracks which server holds each user's connection. When a server fails, clients reconnect to another server, and the connection manager updates the mapping.

### Message Ordering & Storage

Messages must be ordered per conversation. A monotonically increasing sequence number per conversation (stored atomically in the database) provides total order. Chat history is stored in a wide-column database (Cassandra, HBase) with the partition key as conversation_id and the clustering key as message_id for efficient range queries on recent messages.

### Online Presence

A presence service tracks which users are online using heartbeats. Each client sends a heartbeat every N seconds; if no heartbeat is received within a timeout, the user is marked offline. For large friend lists, presence updates are fan-out on read (checked when a user opens a chat) rather than fan-out on write to avoid excessive pub/sub traffic.

### Group Messaging

Group messages are delivered by looking up all group members and sending the message to each member's connection. For small groups (< 100 members), fan-out on write (push to each member's message queue) is efficient. For very large groups or channels, fan-out on read (members pull new messages on open) is more scalable. A hybrid approach is common.

### Delivery Receipts & Sync

Three delivery states — sent (acknowledged by server), delivered (received by recipient device), read (opened by recipient) — are tracked with timestamp markers per message. Multi-device sync uses a per-device sequence pointer; when a device reconnects, it fetches all messages after its last known sequence number.

## Best Practices

- Use WebSockets for real-time delivery with a long-polling fallback for constrained environments.
- Partition chat data by conversation_id for locality and efficient history queries.
- Implement store-and-forward for offline users using per-user message queues.
- Use fan-out on write for small groups and fan-out on read for large channels.
- Design message IDs using Snowflake-style IDs for global uniqueness with embedded timestamp ordering.

## Common Interview Questions

- [ ] How would you handle millions of concurrent WebSocket connections?
- [ ] How do you ensure message ordering in a distributed chat system?
- [ ] Describe the delivery receipt flow for sent → delivered → read.
- [ ] How would you design group messaging for groups of varying sizes?
- [ ] How does multi-device synchronisation work for a single user account?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Message Queues](../concepts/message_queues.md)
- [Load Balancing](../concepts/load_balancing.md)
- [Notification System](../problems/notification_system.md)
