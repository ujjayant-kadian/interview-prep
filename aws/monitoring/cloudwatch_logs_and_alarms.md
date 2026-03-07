# CloudWatch Logs & Alarms

## Overview

Amazon CloudWatch Logs is a fully managed log ingestion and storage service that collects, monitors, and analyzes log data from AWS services and your applications. Logs are organized into log groups (typically one per application or service) and log streams (one per source, such as a container instance or Lambda function). Log data can be retained indefinitely (default) or for a specified retention period from 1 day to 10 years.

CloudWatch Logs provides powerful analysis capabilities. Metric filters extract metric data from log events by matching patterns (e.g., counting occurrences of 'ERROR' to create an error count metric). Subscription filters stream log events in real time to destinations like Lambda, Kinesis Data Streams, or Kinesis Data Firehose for processing. CloudWatch Logs Insights is an interactive query language for analyzing log data — it supports filtering, aggregation, sorting, and visualization, making it possible to quickly investigate issues without external log analysis tools.

CloudWatch Alarms monitor metrics and trigger actions when thresholds are breached. Metric alarms watch a single metric and trigger when it crosses a threshold for a specified number of evaluation periods. Anomaly detection alarms trigger when a metric falls outside an expected band. Composite alarms combine multiple alarms using AND/OR logic to reduce alarm noise — for example, only alerting when both CPU is high AND error rate is elevated. Alarm actions can include SNS notifications, Auto Scaling policies, EC2 actions, and Systems Manager OpsItems.

## Key Concepts

### Log Groups and Log Streams

A log group is a container for log streams that share the same retention, monitoring, and access control settings. A log stream is a sequence of log events from a single source (e.g., a specific container, Lambda function invocation, or EC2 instance). Log events have a timestamp and a message. The CloudWatch Logs agent (or the newer CloudWatch unified agent) collects logs from EC2 instances and on-premises servers. AWS services like Lambda, ECS, and API Gateway send logs to CloudWatch automatically.

### Metric Filters

Metric filters define patterns that CloudWatch Logs looks for in incoming log events. When a match is found, a metric data point is published to CloudWatch Metrics. For example, a filter pattern of '[ERROR]' on an application log group creates a custom metric counting errors. Filter patterns support literal string matching, JSON property matching (e.g., { $.statusCode = 500 }), and space-delimited matching. Metric filters are a bridge between unstructured logs and structured metrics.

### Subscription Filters

Subscription filters stream log events in real time from a log group to a destination for processing or archival. Destinations include Lambda functions (for custom processing), Kinesis Data Streams (for real-time analytics), Kinesis Data Firehose (for loading into S3, Redshift, or Elasticsearch), and CloudWatch Logs in another account (for cross-account log aggregation). A log group can have up to two subscription filters.

### CloudWatch Logs Insights

Logs Insights provides a purpose-built query language for interactively searching and analyzing log data. Queries use a pipe-delimited syntax: fields extract specific fields, filter narrows results, stats computes aggregations (count, sum, avg, min, max, percentile), sort orders results, and limit caps output. Insights automatically discovers fields in JSON-structured logs. It can query multiple log groups simultaneously and visualize results as time-series graphs or tables.

### Alarm Types

Metric alarms evaluate a metric against a static threshold (e.g., CPUUtilization > 80% for 3 consecutive 5-minute periods). Anomaly detection alarms use a machine-learned model to set dynamic thresholds based on historical patterns. Composite alarms combine multiple child alarms using Boolean logic (AND, OR, NOT) — they are useful for reducing alarm fatigue by only triggering when multiple conditions are met simultaneously. Each alarm has three states: OK, ALARM, and INSUFFICIENT_DATA.

## Best Practices

- Set appropriate log retention periods per log group — not all logs need to be retained indefinitely.
- Use structured (JSON) logging to enable efficient querying with CloudWatch Logs Insights.
- Create metric filters for key error patterns and business events to bridge logs and metrics.
- Use composite alarms to reduce alarm noise and only alert on meaningful combinations of conditions.
- Export logs to S3 for long-term archival and cost savings using subscription filters to Firehose.

## Common Interview Questions

- [ ] Explain the relationship between log groups, log streams, and log events.
- [ ] How would you create a CloudWatch alarm that fires when your application error rate exceeds 1%?
- [ ] What is the difference between metric alarms, anomaly detection alarms, and composite alarms?
- [ ] How do subscription filters work? What destinations are supported?
- [ ] Write a CloudWatch Logs Insights query that finds the top 10 most common error messages in the last hour.

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [CloudWatch Metrics](../monitoring/cloudwatch_metrics.md)
- [X-Ray](../monitoring/xray.md)
- [Kinesis Data Firehose](../streaming/kinesis_firehose.md)
