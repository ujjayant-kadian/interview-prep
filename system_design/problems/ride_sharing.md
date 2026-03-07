# Ride Sharing (Uber)

## Overview

Design a ride-sharing platform like Uber or Lyft that matches riders with nearby drivers in real-time, computes routes and ETAs, handles payments, and supports surge pricing during high-demand periods. The system must process millions of location updates per second from active drivers, match riders to drivers within seconds, and provide a reliable trip lifecycle from request to completion.

Key challenges include the geospatial matching problem (finding nearby drivers efficiently), handling real-time location streams at massive scale, computing accurate ETAs with traffic data, implementing dynamic pricing, and ensuring payment reliability with eventual consistency.

## Key Concepts

### Geospatial Indexing

Driver locations are indexed using geospatial data structures for fast nearest-neighbour queries. Geohashing divides the map into grid cells encoded as strings; nearby locations share common prefixes, enabling efficient range queries. QuadTrees recursively divide 2D space into quadrants and are better for non-uniform distributions (dense cities vs sparse rural areas). Google S2 cells provide a more sophisticated sphere-based spatial index.

### Matching & Dispatch

When a rider requests a trip, the dispatch service queries the location index for available drivers within a radius, ranks them by ETA (not just distance — accounts for traffic and road network), and sends a trip offer to the best match. If the driver declines or times out, the offer cascades to the next driver. The matching algorithm may also consider driver ratings, vehicle type, and supply-demand balance.

### Real-Time Location Updates

Active drivers send GPS location updates every few seconds. These updates flow through a high-throughput ingestion pipeline (Kafka) to update the location index. The index is in-memory (Redis with geospatial commands, or a custom QuadTree service) for sub-millisecond queries. Stale locations (no update for > 30 seconds) are automatically pruned.

### Trip Lifecycle & State Machine

A trip progresses through states: requested → matched → driver en route → arrived → trip in progress → completed → payment processed. Each state transition is persisted in a trip database and triggers events (notify rider of driver arrival, start fare meter, process payment). The state machine ensures exactly-once transitions and handles edge cases like cancellations and driver no-shows.

### Surge Pricing

Dynamic pricing adjusts fares based on real-time supply and demand. The system divides the city into zones and computes a surge multiplier per zone based on the ratio of active ride requests to available drivers. Surge pricing is updated every few minutes and displayed to riders before they confirm the trip. It incentivises drivers to move to high-demand areas.

## Best Practices

- Use geohashing or S2 cells for fast nearest-driver queries — avoid brute-force distance calculations.
- Process location updates through a streaming pipeline (Kafka) and update an in-memory spatial index.
- Design the trip lifecycle as an explicit state machine with durable state transitions.
- Compute ETAs using road-network distance (not straight-line) with real-time traffic data.
- Implement surge pricing as a separate, independently scalable service with zone-level granularity.

## Common Interview Questions

- [ ] How would you design the geospatial index for finding nearby drivers?
- [ ] How do you handle millions of driver location updates per second?
- [ ] Describe the trip matching algorithm and how you optimise for ETA.
- [ ] How would you implement surge pricing?
- [ ] How do you ensure the trip lifecycle state machine handles edge cases like cancellations?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Consistent Hashing](../concepts/consistent_hashing.md)
- [Message Queues](../concepts/message_queues.md)
- [Load Balancing](../concepts/load_balancing.md)
- [Rate Limiting](../concepts/rate_limiting.md)
