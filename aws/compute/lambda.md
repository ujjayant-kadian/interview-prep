# AWS Lambda

## Overview

AWS Lambda is a serverless compute service that runs your code in response to events without requiring you to provision or manage servers. You upload your code as a deployment package or container image, configure a trigger, and Lambda handles everything else — scaling, patching, monitoring, and high availability. Lambda supports multiple runtimes including Python, Node.js, Java, Go, .NET, and custom runtimes via the Runtime API.

Lambda functions are invoked by events from many AWS services: API Gateway (HTTP requests), S3 (object creation/deletion), DynamoDB Streams (table changes), SQS (message processing), Kinesis (stream processing), SNS (notifications), EventBridge (scheduled events and event routing), and many more. Invocations can be synchronous (caller waits for response) or asynchronous (event is queued, caller gets acknowledgment immediately).

Lambda scales automatically by running multiple instances of your function in parallel. Each instance handles one request at a time. Concurrency can be managed through reserved concurrency (guaranteed capacity for a function) and provisioned concurrency (pre-initialized instances to avoid cold starts). Cold starts occur when Lambda must create a new execution environment — this involves downloading the code, starting the runtime, and running initialization code. VPC-attached Lambda functions previously had longer cold starts, but Hyperplane ENI improvements have reduced this significantly.

## Key Concepts

### Functions and Triggers

A Lambda function is your code plus its configuration (runtime, handler, memory, timeout, environment variables, IAM execution role). The handler is the entry point that Lambda calls when the function is invoked. Triggers are event sources that invoke the function. Poll-based sources (Kinesis, DynamoDB Streams, SQS) use event source mappings where Lambda polls the source. Push-based sources (S3, SNS, API Gateway) invoke the function directly via the Lambda Invoke API.

### Lambda Layers

Layers are ZIP archives containing libraries, custom runtimes, or other dependencies. They let you keep deployment packages small, share common code across functions, and separate business logic from dependencies. A function can use up to 5 layers. Layers are extracted to the /opt directory in the execution environment. AWS provides managed layers for common use cases. Layers are versioned and immutable — each update creates a new version.

### Concurrency and Scaling

Lambda automatically scales by creating new instances of the function. The account has a default regional concurrency limit (typically 1,000). Reserved concurrency sets a maximum number of concurrent instances for a function, both capping it and guaranteeing that capacity. Provisioned concurrency keeps a specified number of execution environments initialized and warm, eliminating cold starts for latency-sensitive applications. Burst concurrency allows rapid initial scaling up to 3,000 instances in supported Regions.

### Cold Starts

A cold start is the latency added when Lambda creates a new execution environment. It includes downloading the deployment package, starting the runtime, and executing initialization code outside the handler. Cold starts are typically 100ms-1s for interpreted languages (Python, Node.js) and 1-10s for compiled languages (Java, .NET). Mitigation strategies include provisioned concurrency, keeping packages small, lazy-loading SDK clients, and choosing lighter runtimes.

### VPC Configuration

Lambda functions can be configured to access resources inside a VPC by specifying subnets and security groups. Lambda creates Hyperplane ENIs in the specified subnets, which are shared across execution environments. For internet access from a VPC-attached Lambda, you need a NAT Gateway in a public subnet. To access AWS services without internet, use VPC endpoints. VPC-attached Lambdas should be placed in private subnets across multiple AZs.

## Best Practices

- Keep functions small, single-purpose, and stateless — store state in DynamoDB, S3, or ElastiCache.
- Minimize deployment package size to reduce cold start times; use layers for shared dependencies.
- Set reserved concurrency to prevent a single function from consuming all available account concurrency.
- Initialize SDK clients and database connections outside the handler to reuse them across warm invocations.
- Use structured logging and AWS X-Ray for observability in distributed serverless architectures.

## Common Interview Questions

- [ ] What is a cold start in Lambda and how would you mitigate it for a latency-sensitive API?
- [ ] How does Lambda scaling work? What is the difference between reserved and provisioned concurrency?
- [ ] Explain the different invocation models (synchronous, asynchronous, poll-based). Give an example of each.
- [ ] How do you give a Lambda function access to resources in a VPC while still allowing internet access?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Kinesis Data Streams](../streaming/kinesis_data_streams.md)
- [DynamoDB](../databases/dynamodb.md)
- [IAM](../core_concepts/iam.md)
- [CloudWatch Metrics](../monitoring/cloudwatch_metrics.md)
