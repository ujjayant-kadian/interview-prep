# Shared Responsibility Model

## Overview

The AWS Shared Responsibility Model defines the division of security and compliance responsibilities between AWS and the customer. AWS is responsible for the security 'of' the cloud — the physical infrastructure, hardware, networking, and the managed services' own software. The customer is responsible for security 'in' the cloud — configuring services securely, managing access, encrypting data, and patching guest operating systems.

The exact split of responsibilities varies depending on the service type. For Infrastructure services (EC2, VPC), the customer manages the guest OS, firewall configuration, and application-level security. For Container services (RDS, ECS), AWS manages the OS and platform, but the customer manages network access and data. For Abstracted services (S3, DynamoDB, Lambda), AWS handles most of the infrastructure stack, and the customer focuses on data classification, IAM policies, and client-side encryption.

Understanding this model is critical for compliance, audit, and incident response. For example, if an EC2 instance is compromised because the guest OS was not patched, that is the customer's responsibility. If the underlying hypervisor has a vulnerability, that is AWS's responsibility. AWS provides services like AWS Config, Security Hub, GuardDuty, and Inspector to help customers fulfill their side of the model.

## Key Concepts

### AWS Responsibilities (Security OF the Cloud)

AWS is responsible for protecting the infrastructure that runs all AWS services. This includes the physical security of data centers (biometric access, surveillance, environmental controls), the hardware infrastructure (servers, storage, networking equipment), the software infrastructure (host OS, virtualization layer, hypervisor), and the global network infrastructure connecting Regions and AZs. AWS undergoes regular third-party audits and publishes compliance reports through AWS Artifact.

### Customer Responsibilities (Security IN the Cloud)

Customers are responsible for everything they put in the cloud and how they configure AWS services. This includes managing IAM users, roles, and policies; configuring security groups and NACLs; encrypting data at rest and in transit; patching guest operating systems and applications on EC2 instances; and ensuring compliance with their own regulatory requirements. The customer is always responsible for their data, including classification, access control, and backup.

### Infrastructure vs Container vs Abstracted Services

The responsibility split shifts depending on the service type. Infrastructure services (EC2, EBS) give customers the most control and the most responsibility — you manage the OS, middleware, and application. Container services (RDS, EMR) are managed platforms where AWS handles the OS and patching, but you configure networking and access. Abstracted services (S3, Lambda, DynamoDB) remove almost all infrastructure management, leaving customers responsible for data and access control.

### Compliance and Audit

AWS maintains compliance with dozens of standards (SOC 1/2/3, ISO 27001, PCI DSS, HIPAA, FedRAMP). Customers can access audit reports through AWS Artifact. However, compliance of the customer's workload is the customer's responsibility. AWS Config and Security Hub help monitor compliance posture, while services like Macie (for S3 data classification) and Inspector (for vulnerability assessment) help customers identify gaps.

## Best Practices

- Map the shared responsibility model to your specific service choices — know exactly what you are responsible for with each service.
- Use managed services (RDS, ECS Fargate, Lambda) to shift more operational responsibility to AWS when appropriate.
- Automate security controls (patching, configuration checks, key rotation) to reduce human error.
- Use AWS Config rules, Security Hub, and GuardDuty to continuously monitor your security posture.

## Common Interview Questions

- [ ] Explain the AWS Shared Responsibility Model. What is AWS responsible for vs the customer?
- [ ] How does the responsibility model differ between EC2, RDS, and Lambda?
- [ ] If a data breach occurs due to a misconfigured S3 bucket, who is responsible and why?
- [ ] What AWS services help customers fulfill their side of the shared responsibility model?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [IAM](../core_concepts/iam.md)
- [Well-Architected Framework](../core_concepts/well_architected_framework.md)
- [S3](../storage/s3.md)
