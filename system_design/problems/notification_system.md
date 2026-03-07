# Notification System

## Overview

Design a notification system that delivers push notifications (iOS APNs, Android FCM), SMS, and email to millions of users with low latency and high reliability. Notifications are triggered by events — a new message, a price drop, a friend request — and must be delivered through the right channel based on user preferences and device capabilities.

Key challenges include supporting multiple delivery channels with different APIs and failure modes, handling rate limiting per user (to avoid notification fatigue), ensuring at-least-once delivery without spamming, supporting templated and personalised content, and providing analytics on delivery rates and open rates.

## Key Concepts

### Multi-Channel Delivery

The system must integrate with Apple Push Notification Service (APNs), Firebase Cloud Messaging (FCM), SMS gateways (Twilio), and email services (SES, SendGrid). Each channel has different payload formats, rate limits, and reliability characteristics. A channel adapter pattern abstracts each provider behind a common interface, making it easy to add new channels.

### Event-Driven Architecture

Notification triggers are published as events to a message queue (Kafka, SQS). Notification workers consume events, resolve user preferences and device tokens, render templates, and dispatch to the appropriate channel. This decoupling allows the triggering service to fire-and-forget, and the notification system to retry independently.

### User Preferences & Throttling

Users should be able to opt in/out of notification types and channels. A preferences service stores these settings and is consulted before every send. Rate limiting per user (e.g., max 5 push notifications per hour) prevents notification fatigue. Priority levels (urgent vs marketing) allow important notifications to bypass throttles.

### Reliability & Retry

Notifications must be delivered at least once. Failed deliveries are retried with exponential backoff. Permanent failures (invalid device token, unsubscribed email) are detected and the user's channel registration is updated. A dead letter queue captures notifications that fail after all retries for manual investigation.

### Analytics & Tracking

Track delivery status (sent, delivered, opened, clicked) per notification. Push providers return delivery receipts; emails use tracking pixels and click-wrapped URLs. Aggregate analytics (delivery rate, open rate per campaign) are computed in a stream processing pipeline (Kafka Streams, Flink) and stored for dashboards.

## Best Practices

- Use a message queue to decouple event triggers from notification delivery.
- Implement per-user rate limiting to prevent notification fatigue.
- Abstract channel-specific logic behind adapters to easily add or swap providers.
- Use dead letter queues for notifications that fail after all retry attempts.
- Support templated notifications with personalisation tokens for scalable content management.

## Common Interview Questions

- [ ] How would you design a notification system that supports push, SMS, and email?
- [ ] How do you prevent sending duplicate notifications?
- [ ] How would you handle rate limiting on a per-user basis?
- [ ] Describe the retry strategy for failed notification deliveries.
- [ ] How would you track notification delivery and open rates?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Message Queues](../concepts/message_queues.md)
- [Rate Limiting](../concepts/rate_limiting.md)
- [Chat / Messaging System](../problems/chat_system.md)
