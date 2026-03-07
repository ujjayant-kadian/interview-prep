# Auto Scaling

## Overview

AWS Auto Scaling automatically adjusts compute capacity to maintain steady, predictable performance at the lowest possible cost. The most common form is EC2 Auto Scaling, which manages a group of EC2 instances (an Auto Scaling Group or ASG) to ensure the right number of instances are running to handle the application load. Auto Scaling works with Elastic Load Balancing to distribute traffic across healthy instances.

An ASG is defined by a launch template (or launch configuration — now legacy), which specifies the instance type, AMI, key pair, security groups, and user data. The ASG maintains a minimum, desired, and maximum instance count across specified subnets (typically spanning multiple AZs for high availability). If an instance fails health checks, the ASG terminates it and launches a replacement.

Scaling policies determine when and how the ASG changes capacity. Target Tracking scaling adjusts capacity to keep a metric (e.g., average CPU at 50%) at a target value — this is the simplest and most recommended approach. Step Scaling adds or removes capacity in increments based on CloudWatch alarm thresholds. Scheduled Scaling adjusts capacity based on a time schedule for predictable demand patterns. Predictive Scaling uses machine learning to forecast demand and pre-provisions capacity. Cooldown periods prevent the ASG from launching or terminating instances before previous scaling activities take effect.

## Key Concepts

### Launch Templates

Launch templates are versioned specifications for launching EC2 instances. They define the AMI, instance type, key pair, security groups, EBS volumes, user data, IAM instance profile, and network interfaces. Unlike the older launch configurations, templates support versioning, multiple instance types, and Spot/On-Demand mixed instances. You should always use launch templates over launch configurations, which are now considered legacy.

### Auto Scaling Groups (ASG)

An ASG manages a collection of EC2 instances as a logical unit. It defines the minimum (floor), desired (target), and maximum (ceiling) number of instances. The ASG distributes instances across AZs and rebalances if one AZ becomes unhealthy or has fewer instances. Health checks can be EC2 status checks (default) or ELB health checks (recommended when behind a load balancer). The ASG replaces instances that fail health checks automatically.

### Scaling Policies

Target Tracking is the recommended policy type — you specify a target value for a metric (e.g., 'keep average CPU at 50%') and ASG automatically adjusts capacity. Step Scaling uses CloudWatch alarms to trigger scaling actions in defined steps (e.g., add 2 instances when CPU > 70%, add 4 when CPU > 90%). Simple Scaling performs a single adjustment and waits for the cooldown period. Scheduled Scaling sets the capacity to specific values at specific times, useful for predictable daily or weekly patterns.

### Cooldown Periods

A cooldown period is the time after a scaling activity during which the ASG does not launch or terminate additional instances. This gives newly launched instances time to start handling traffic and for metrics to stabilize. The default cooldown is 300 seconds. Target tracking policies manage their own scaling cooldowns. If scaling happens too aggressively (thrashing), increase the cooldown period. If scaling is too slow to react, decrease it.

## Best Practices

- Use target tracking scaling policies as the default — they are simplest and handle most use cases well.
- Spread ASG instances across multiple AZs for high availability and use ELB health checks.
- Use mixed instance types with Spot Instances in the ASG for cost optimization of fault-tolerant workloads.
- Configure proper warm-up periods so that new instances are not evaluated for scaling until they are ready to serve traffic.

## Common Interview Questions

- [ ] What are the different types of Auto Scaling policies? When would you use each?
- [ ] How does an Auto Scaling Group maintain high availability across Availability Zones?
- [ ] What is the difference between a launch template and a launch configuration? Why prefer templates?
- [ ] Explain the cooldown period. What problems does it solve and what happens if it is set too high or too low?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [EC2](../compute/ec2.md)
- [Elastic Load Balancing](../networking/elb.md)
- [CloudWatch Metrics](../monitoring/cloudwatch_metrics.md)
