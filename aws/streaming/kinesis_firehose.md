# Kinesis Data Firehose

## Overview

Amazon Kinesis Data Firehose is a fully managed service for delivering real-time streaming data to destinations such as Amazon S3, Amazon Redshift, Amazon OpenSearch Service, Splunk, and custom HTTP endpoints. Unlike Kinesis Data Streams, Firehose is a delivery service — you do not need to write consumer applications or manage shards. You simply create a delivery stream, configure the destination, and send data to it.

Firehose automatically buffers incoming data and delivers it in batches based on buffer size (1-128 MB) and buffer interval (60-900 seconds), whichever condition is met first. This batching is essential for efficient delivery to destinations like S3 (which performs better with fewer, larger files) and Redshift (which uses COPY commands for bulk loading). Firehose scales automatically to match the throughput of incoming data.

Data transformation is a powerful Firehose feature. You can attach a Lambda function to the delivery stream to transform records before delivery — for example, converting JSON to Parquet/ORC for S3, enriching records with additional data, filtering out unwanted records, or converting formats. Firehose also supports data format conversion natively using Apache Parquet or ORC, compressing data (gzip, Snappy, zip), and encrypting data using KMS. Failed records can be delivered to a separate S3 bucket for analysis.

## Key Concepts

### Delivery Streams

A delivery stream is the fundamental entity in Firehose. Data sources send records to a delivery stream using the PutRecord or PutRecordBatch API, or the data can come from Kinesis Data Streams. The delivery stream is configured with a destination (S3, Redshift, OpenSearch, Splunk, HTTP endpoint), buffer settings, optional transformation, and optional backup. You do not manage shards or partitions — Firehose automatically scales.

### Destinations

Firehose supports several destinations: S3 is the most common, delivering data as objects with configurable prefixes and partitioning. Redshift delivery first stages data in S3 and then issues a COPY command. OpenSearch delivers data as documents for search and analytics. Splunk delivers data for SIEM and operational analysis. HTTP endpoints enable custom destinations. Each destination has specific configuration options for format, compression, and error handling.

### Buffering

Firehose buffers incoming data before delivering it to the destination. The buffer size (1-128 MB) and buffer interval (60-900 seconds) control when data is flushed. Whichever condition is met first triggers delivery. For near-real-time use cases, set a lower buffer interval (60 seconds) and a smaller buffer size. For cost-efficient batch delivery, use larger buffers. Firehose guarantees at-least-once delivery, so destination applications should handle potential duplicates.

### Data Transformation

Firehose can invoke a Lambda function to transform records before delivery. The Lambda function receives a batch of records, processes each one, and returns them with a status (Ok, Dropped, or ProcessingFailed). Common transformations include format conversion (e.g., CSV to JSON), data enrichment, record filtering, and aggregation. Firehose also supports native format conversion to Apache Parquet or ORC (using a Glue Data Catalog table schema), which is more efficient than using Lambda for format conversion.

## Best Practices

- Use native Parquet/ORC conversion for S3 destinations to reduce storage costs and improve query performance with Athena.
- Set buffer size and interval based on your latency requirements — lower values for near-real-time, higher for batch efficiency.
- Enable S3 backup for transformed or failed records to avoid data loss and enable debugging.
- Use dynamic partitioning to organize S3 output by keys (e.g., date, region) for efficient querying.

## Common Interview Questions

- [ ] How does Kinesis Data Firehose differ from Kinesis Data Streams? When would you use each?
- [ ] Explain how Firehose buffering works. What trade-offs exist between buffer size and buffer interval?
- [ ] How does data transformation with Lambda work in Firehose? What are the possible return statuses?
- [ ] Describe a pipeline where Firehose delivers data to S3 in Parquet format for Athena querying.

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Kinesis Data Streams](../streaming/kinesis_data_streams.md)
- [S3](../storage/s3.md)
- [Lambda](../compute/lambda.md)
