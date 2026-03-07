# CloudFront

## Overview

Amazon CloudFront is a global content delivery network (CDN) service that accelerates delivery of websites, APIs, video content, and other web assets. CloudFront delivers content through a worldwide network of edge locations. When a user requests content, the request is routed to the edge location with the lowest latency, so content is served from the location closest to the user. If the content is not at the edge, CloudFront retrieves it from the origin and caches it.

A CloudFront distribution is the configuration entity that tells CloudFront where to get the content (origins) and how to deliver it (cache behaviors). Origins can be S3 buckets, ALBs, NLBs, EC2 instances, API Gateway APIs, or any HTTP server. Cache behaviors define URL path patterns and how CloudFront handles requests matching those patterns — including which origin to use, whether to forward query strings, headers, or cookies, TTL settings, and whether to require HTTPS.

CloudFront supports Origin Access Control (OAC) to restrict S3 access so content can only be accessed through CloudFront, not directly from S3. Lambda@Edge and CloudFront Functions let you run code at edge locations to customize content delivery — for example, modifying request/response headers, URL rewriting, A/B testing, authentication at the edge, or generating responses without going to the origin. CloudFront integrates with AWS WAF for web application firewall protection and AWS Shield for DDoS protection.

## Key Concepts

### Distributions and Origins

A distribution is the CloudFront configuration that maps domain names to origins. It defines one or more origins (where CloudFront fetches content from) and cache behaviors (rules for how to handle requests). Origins can be S3 buckets, HTTP servers, ALBs, or Media Services. Origin groups provide origin failover — if the primary origin returns an error, CloudFront automatically routes to a secondary origin. Each distribution gets a CloudFront domain name (d1234.cloudfront.net) and can be associated with custom domain names via CNAME records.

### Cache Behaviors

Cache behaviors control how CloudFront processes requests for different URL patterns. Each distribution has a default behavior (matching all paths) and can have additional behaviors for specific path patterns (e.g., /api/*, /images/*). Behaviors specify the origin, viewer protocol policy (HTTP/HTTPS/redirect), allowed HTTP methods, cache policy (what to include in the cache key), and origin request policy (what to forward to the origin). Cache policies control TTLs and which headers, cookies, and query strings are included in the cache key.

### Origin Access Control (OAC)

OAC restricts access to S3 origins so content can only be accessed through CloudFront, not by directly accessing the S3 URL. You create an OAC configuration, associate it with the CloudFront distribution, and update the S3 bucket policy to allow access only from the CloudFront distribution's OAC. OAC replaces the older Origin Access Identity (OAI) mechanism and supports additional features like server-side encryption with KMS.

### Lambda@Edge and CloudFront Functions

Lambda@Edge runs Lambda functions at CloudFront edge locations in response to four events: viewer request, viewer response, origin request, and origin response. Use cases include URL rewriting, authentication, A/B testing, and dynamic content generation. CloudFront Functions are lighter-weight, running at the edge for viewer request and viewer response events with sub-millisecond execution time. They are ideal for simple transformations like header manipulation, URL redirects, and cache key normalization.

## Best Practices

- Use Origin Access Control to restrict S3 bucket access to CloudFront only, preventing direct S3 access.
- Configure appropriate TTLs based on how frequently content changes — longer for static assets, shorter for dynamic content.
- Use CloudFront Functions for simple, high-volume request/response manipulations; use Lambda@Edge for complex logic.
- Enable AWS WAF on CloudFront distributions to protect against common web exploits and bot traffic.

## Common Interview Questions

- [ ] How does CloudFront improve performance? Explain the request flow for a cache hit vs cache miss.
- [ ] What is Origin Access Control and why is it important for S3 origins?
- [ ] Compare Lambda@Edge and CloudFront Functions. When would you use each?
- [ ] How would you set up CloudFront for a single-page application hosted on S3 with an API backend on ALB?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [S3](../storage/s3.md)
- [Route 53](../networking/route53.md)
- [Regions & Availability Zones](../core_concepts/regions_and_azs.md)
