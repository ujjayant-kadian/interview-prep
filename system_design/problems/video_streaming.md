# Video Streaming (YouTube)

## Overview

Design a video streaming platform like YouTube or Netflix that supports video upload, transcoding into multiple resolutions and formats, adaptive bitrate streaming, and serving video to millions of concurrent viewers globally. The system must handle petabytes of video storage, minimise buffering through CDN distribution, and provide features like search, recommendations, comments, and live streaming.

Key challenges include the video processing pipeline (transcoding is CPU-intensive and time-consuming), efficient delivery via CDN with adaptive bitrate streaming (HLS, DASH), storage cost optimisation (tiered storage for hot vs cold videos), and building a recommendation engine that surfaces relevant content.

## Key Concepts

### Video Upload & Processing Pipeline

When a user uploads a video, it is stored in blob storage (S3) and a transcoding job is queued. The transcoding service converts the original video into multiple resolutions (360p, 720p, 1080p, 4K) and formats (H.264, VP9, AV1). Each resolution is split into small segments (2-10 seconds) for adaptive streaming. A manifest file (M3U8 for HLS, MPD for DASH) lists all available segments and quality levels.

### Adaptive Bitrate Streaming

The video player monitors the user's network bandwidth and buffer level, dynamically switching between quality levels mid-stream without interruption. When bandwidth drops, the player requests lower-resolution segments; when it recovers, it switches back to higher quality. This is the key to minimising buffering while maximising quality.

### CDN & Storage

Video segments are distributed across a CDN with edge servers worldwide. Popular videos are cached at the edge; long-tail content may require fetching from the origin. Tiered storage places frequently accessed videos on fast storage (SSD) and older, rarely watched videos on cheaper cold storage (S3 Glacier). A popularity-based caching policy determines placement.

### Metadata & Search

Video metadata (title, description, tags, thumbnail, duration, upload date) is stored in a search-optimised store like Elasticsearch. The search service supports full-text search, filtering, and ranking by relevance, recency, and popularity. Auto-generated captions (speech-to-text) provide additional searchable content.

### Recommendation Engine

Recommendations are generated using collaborative filtering (users who watched X also watched Y), content-based filtering (similar titles, tags, categories), and deep learning models trained on user engagement data. Candidate generation narrows millions of videos to thousands; a ranking model scores and orders the final recommendations.

## Best Practices

- Transcode into multiple resolutions and segment for adaptive bitrate streaming (HLS/DASH).
- Use a message queue to decouple video upload from the transcoding pipeline.
- Distribute video segments via CDN and use tiered storage for cost optimisation.
- Generate thumbnails and process metadata asynchronously after upload.
- Implement resumable uploads using chunked upload protocols for large video files.

## Common Interview Questions

- [ ] Describe the video processing pipeline from upload to playback-ready.
- [ ] How does adaptive bitrate streaming minimise buffering?
- [ ] How would you design the storage layer to handle petabytes of video cost-effectively?
- [ ] How would you handle live streaming in addition to on-demand video?
- [ ] Describe how you would build a video recommendation system.

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [CDN](../concepts/cdn.md)
- [Message Queues](../concepts/message_queues.md)
- [Database Sharding & Replication](../concepts/sharding_replication.md)
