# CloudWatch Metrics

## Overview

Amazon CloudWatch Metrics is the foundational monitoring service in AWS that collects and tracks metrics — time-ordered data points representing the behavior of your resources and applications. Every AWS service publishes metrics to CloudWatch automatically (e.g., EC2 CPUUtilization, ELB RequestCount, Lambda Duration), and you can publish custom metrics from your applications using the PutMetricData API or the CloudWatch embedded metrics format.

Metrics are organized using three dimensions: namespace (a container for metrics, e.g., AWS/EC2, AWS/ECS), metric name (e.g., CPUUtilization), and dimensions (name-value pairs that identify the specific resource, e.g., InstanceId=i-1234). Statistics (Average, Sum, Minimum, Maximum, SampleCount, percentiles) summarize the data points in a period. Standard resolution metrics have a 1-minute period; high-resolution metrics can have periods as low as 1 second.

CloudWatch Metric Math lets you create new time series by performing mathematical expressions on existing metrics — for example, calculating error rates as errors/total_requests or deriving per-instance metrics. Anomaly detection uses machine learning to create a band of expected values for a metric, enabling alarms that trigger when a metric is anomalous rather than just above or below a static threshold. This is particularly useful for metrics with daily or weekly seasonal patterns.

## Key Concepts

### Namespaces and Dimensions

Namespaces are containers that isolate metrics from different services or applications. AWS services use namespaces like AWS/EC2, AWS/ECS, AWS/Lambda. Custom metrics should use your own namespace (e.g., MyApp/Backend). Dimensions are name-value pairs that uniquely identify a metric. For example, CPUUtilization in the AWS/EC2 namespace is further qualified by the InstanceId dimension. A metric is uniquely identified by its namespace, name, and dimension combination. You can have up to 30 dimensions per metric.

### Statistics and Periods

When you retrieve metrics, you specify a period (the length of time to aggregate data, in seconds) and a statistic. Available statistics are Sum, Average, Minimum, Maximum, SampleCount, and percentiles (p50, p90, p99, etc.). The right statistic depends on the metric: use Average for CPU utilization, Sum for request counts, Maximum for latency spikes, and p99 for tail latency analysis. Standard metrics are available at 1-minute resolution; basic monitoring for EC2 provides 5-minute resolution.

### Custom Metrics

You can publish your own metrics to CloudWatch using PutMetricData (up to 1,000 data points per call) or the CloudWatch embedded metrics format (which extracts metrics from structured log events). Custom metrics support high-resolution mode (1-second granularity) for low-latency monitoring. Common custom metrics include business KPIs (orders per minute, revenue), application metrics (queue depth, cache hit rate), and infrastructure metrics not provided natively.

### High-Resolution Metrics

High-resolution metrics allow you to publish and retrieve data at 1-second granularity, compared to the standard 1-minute resolution. They are published using PutMetricData with a StorageResolution of 1 second. High-resolution metrics are useful for detecting very short spikes or drops that would be smoothed out at 1-minute resolution. They cost more than standard metrics and are retained at 1-second resolution for 3 hours, then aggregated to 1-minute for 15 days, 5-minute for 63 days, and 1-hour for 455 days.

### Metric Math and Anomaly Detection

Metric Math lets you compute new metrics from existing ones using mathematical expressions. Functions include METRICS() to reference all metrics, IF/AND/OR for conditionals, RATE for per-second rates, and standard arithmetic operators. Anomaly Detection trains a model on 2 weeks of historical data to establish a band of expected values. You can then create anomaly detection alarms that trigger when the metric goes outside the expected band. The model automatically accounts for hourly, daily, and weekly patterns.

## Best Practices

- Use detailed monitoring (1-minute) for production EC2 instances and Auto Scaling groups for faster reaction to changes.
- Publish custom metrics for business-level KPIs alongside infrastructure metrics for a complete view.
- Use anomaly detection alarms instead of static thresholds for metrics that have natural seasonal variation.
- Organize custom metrics with meaningful namespaces and dimensions to enable efficient querying and dashboarding.

## Common Interview Questions

- [ ] Explain the structure of a CloudWatch metric: namespace, dimensions, statistics, and periods.
- [ ] What is the difference between standard and high-resolution metrics? When would you use high-resolution?
- [ ] How does CloudWatch Metric Math work? Give an example of computing an error rate.
- [ ] Describe CloudWatch Anomaly Detection. How does it differ from a static threshold alarm?
- [ ] How would you publish custom metrics from an application? What are the options?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [CloudWatch Logs & Alarms](../monitoring/cloudwatch_logs_and_alarms.md)
- [Auto Scaling](../compute/auto_scaling.md)
- [EC2](../compute/ec2.md)
- [ECS](../compute/ecs.md)
