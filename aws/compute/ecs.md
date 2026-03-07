# ECS (Elastic Container Service)

## Overview

Amazon Elastic Container Service (ECS) is a fully managed container orchestration service that simplifies deploying, managing, and scaling containerized applications. ECS tightly integrates with the AWS ecosystem — IAM for security, ALB/NLB for load balancing, CloudWatch for monitoring, and ECR for container image storage. It is the preferred choice over EKS when you want container orchestration without the operational complexity of Kubernetes.

ECS has three key abstractions: Task Definitions (blueprints describing one or more containers), Tasks (running instances of a task definition), and Services (long-running tasks maintained at a desired count with load balancing and deployment strategies). Task definitions specify the Docker image, CPU/memory requirements, port mappings, environment variables, logging configuration, IAM task role, and more.

ECS supports two launch types: EC2 and Fargate. With the EC2 launch type, you manage the underlying EC2 instances that form the cluster, giving you control over instance types, placement, and cost optimization through Spot/Reserved Instances. With Fargate, AWS manages the infrastructure entirely — you just define CPU and memory requirements per task, and AWS handles provisioning, scaling, and patching. Fargate reduces operational overhead but can be more expensive at scale. Service discovery via AWS Cloud Map enables services to find each other using DNS names.

## Key Concepts

### Clusters

An ECS cluster is a logical grouping of tasks or services. For the EC2 launch type, the cluster contains registered EC2 instances (container instances) running the ECS agent. For Fargate, the cluster is purely logical — there are no instances to manage. A cluster can contain a mix of EC2 and Fargate tasks. Capacity Providers let you define strategies for how tasks are distributed across EC2 Auto Scaling groups and Fargate, enabling cost-optimized placement.

### Task Definitions

A task definition is a JSON document that describes one or more containers (up to 10) that form your application. It specifies the Docker image to use, CPU and memory allocations, port mappings, environment variables, logging driver (typically awslogs for CloudWatch), IAM task execution role (for pulling images and writing logs), IAM task role (for application-level AWS API calls), volumes, health checks, and container dependencies. Task definitions are versioned — each update creates a new revision.

### Services

An ECS service maintains a desired number of running tasks and integrates with load balancers for traffic distribution. Services support rolling update deployments (configurable minimum healthy percent and maximum percent) and blue/green deployments via CodeDeploy. If a task fails health checks or crashes, the service scheduler automatically replaces it. Services can be configured with auto-scaling based on CloudWatch metrics like CPU utilization, memory utilization, or custom application metrics.

### EC2 vs Fargate Launch Types

The EC2 launch type runs containers on a cluster of EC2 instances you manage. You control the instance type, AMI, networking mode, and can use Spot Instances for cost savings. You are responsible for patching, scaling, and monitoring the instances. Fargate is serverless — you specify CPU and memory per task and AWS handles the rest. Fargate is simpler to operate, charges per vCPU and memory per second, and is ideal when you do not need instance-level access or want to minimize operational burden.

### Amazon ECR (Elastic Container Registry)

ECR is a fully managed Docker container registry that stores, manages, and deploys container images. It integrates with ECS for seamless image pulls, supports image scanning for vulnerabilities using Clair and Amazon Inspector, and provides lifecycle policies to automatically clean up old images. ECR supports both private repositories (default) and public repositories (ECR Public). Images are encrypted at rest and transfers use HTTPS.

## Best Practices

- Use Fargate for new workloads unless you need GPU support, specific instance types, or cost optimization at very high scale.
- Separate the task execution role (for ECS infrastructure operations) from the task role (for application permissions).
- Use awslogs log driver to stream container logs to CloudWatch Logs for centralized monitoring.
- Implement health checks in task definitions and ALB target groups to ensure unhealthy tasks are replaced.
- Use ECS Exec for debugging — it provides interactive shell access to running containers without SSH.

## Common Interview Questions

- [ ] Explain the ECS architecture: what are clusters, task definitions, tasks, and services?
- [ ] Compare EC2 and Fargate launch types. When would you choose each?
- [ ] How does ECS service auto-scaling work? What metrics would you scale on?
- [ ] Describe how you would implement a blue/green deployment with ECS.
- [ ] How does ECS integrate with IAM? Explain the difference between the task execution role and the task role.

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [EC2](../compute/ec2.md)
- [Elastic Load Balancing](../networking/elb.md)
- [IAM](../core_concepts/iam.md)
- [CloudWatch Metrics](../monitoring/cloudwatch_metrics.md)
