# AWS X-Ray

## Overview

AWS X-Ray is a distributed tracing service that helps you analyze and debug production and distributed applications. X-Ray collects data about requests as they travel through your application, providing an end-to-end view of how requests flow from the client through the application's components (API Gateway, Lambda, ECS, EC2, DynamoDB, SQS, SNS, etc.). This visibility is essential for identifying performance bottlenecks, understanding dependencies, and troubleshooting errors in microservices architectures.

X-Ray represents a request's journey as a trace, which is composed of segments and subsegments. A segment records the work done by a single service or resource, including the service name, request/response details, and timing. Subsegments provide more granular detail about downstream calls made within a segment — for example, a call to DynamoDB or an external HTTP API. Together, segments and subsegments form a trace tree that visualizes the complete request path.

X-Ray integrates natively with many AWS services. Lambda, API Gateway, and App Runner support active tracing with a simple configuration toggle. For ECS, EC2, and EKS workloads, you instrument your application using the X-Ray SDK or the OpenTelemetry SDK with the X-Ray exporter, and run the X-Ray daemon as a sidecar container. Sampling rules control the percentage of requests traced, balancing observability with cost. The X-Ray service map provides a visual representation of your application's architecture and the health of each component.

## Key Concepts

### Traces, Segments, and Subsegments

A trace represents a single request from start to finish, identified by a unique trace ID propagated via HTTP headers (X-Amzn-Trace-Id). A segment is the data recorded by a single service that handled part of the request, including service name, host, start/end time, and HTTP request/response data. Subsegments record downstream calls made within a segment — for example, a Lambda function calling DynamoDB creates a subsegment for the DynamoDB call with timing, table name, and any errors.

### Service Map

The service map is an automatically generated visual representation of your application's architecture based on trace data. Each node represents a service (identified by its segment name), and edges represent calls between services. The map shows response time distributions, request counts, and error rates for each node and edge. It is invaluable for understanding the topology of a distributed system, identifying bottleneck services, and seeing the blast radius of failures.

### Sampling Rules

Sampling rules determine which requests are traced to control cost and overhead. The default rule traces the first request each second (reservoir) and then 5% of subsequent requests (fixed rate). You can create custom rules that match on URL path, HTTP method, service name, or host, and specify a different reservoir and rate. For example, you might trace 100% of requests to a critical endpoint and only 1% of health check requests. Rules are evaluated in priority order.

### Annotations and Metadata

Annotations are key-value pairs indexed by X-Ray for use in filter expressions. They let you search for traces with specific characteristics (e.g., annotation.customerId = '12345' or annotation.paymentType = 'credit_card'). Annotations are limited to string, number, or boolean values. Metadata is additional structured data attached to segments or subsegments that is not indexed and cannot be used for searching, but is visible when viewing a specific trace — useful for debugging details like request payloads.

## Best Practices

- Use annotations to tag traces with business-relevant information (user ID, tenant, feature flag) for efficient searching.
- Configure sampling rules to trace all requests for critical paths and a lower percentage for high-volume, low-value endpoints.
- Run the X-Ray daemon as a sidecar container in ECS and EKS for non-serverless workloads.
- Combine X-Ray traces with CloudWatch Logs and Metrics for comprehensive observability (traces, logs, metrics).

## Common Interview Questions

- [ ] What is the difference between a segment and a subsegment in X-Ray?
- [ ] How would you use X-Ray to debug a slow API request in a microservices architecture?
- [ ] Explain X-Ray sampling rules. Why is sampling necessary and how do you configure it?
- [ ] What is the difference between X-Ray annotations and metadata? When would you use each?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [CloudWatch Metrics](../monitoring/cloudwatch_metrics.md)
- [CloudWatch Logs & Alarms](../monitoring/cloudwatch_logs_and_alarms.md)
- [Lambda](../compute/lambda.md)
