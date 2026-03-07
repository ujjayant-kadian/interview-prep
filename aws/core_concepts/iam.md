# IAM (Identity and Access Management)

## Overview

AWS Identity and Access Management (IAM) is the service that controls authentication and authorization across your entire AWS environment. Every API call made to AWS is evaluated against IAM policies to determine whether the request should be allowed or denied. IAM is a global service — users, groups, roles, and policies you create are available across all AWS regions without replication delays.

IAM follows the principle of least privilege: by default, all permissions are denied, and you must explicitly grant access through policies. Policies are JSON documents that specify Effect (Allow/Deny), Action (API calls), Resource (ARNs), and optional Conditions. There are two major policy types: identity-based policies (attached to users, groups, or roles) and resource-based policies (attached directly to resources like S3 buckets or SQS queues). When both exist, the union of permissions applies, except that an explicit Deny always wins.

IAM roles are the preferred mechanism for granting permissions to AWS services, applications running on EC2, and federated users. Roles use the AWS Security Token Service (STS) to issue temporary credentials, which is more secure than long-lived access keys. Multi-Factor Authentication (MFA) adds a second layer of protection and can be required via IAM policy conditions for sensitive operations.

## Key Concepts

### Users, Groups, and Roles

IAM users represent individual people or applications that interact with AWS. Each user can have console access (password) and/or programmatic access (access key ID + secret). Groups are collections of users that share the same permissions — a user can belong to multiple groups. Roles are identities meant to be assumed temporarily by users, services, or external identities; they have no long-term credentials. Instead, when a role is assumed, STS issues temporary credentials (access key, secret, and session token) that expire.

### IAM Policies

Policies are JSON documents that define permissions. A policy contains one or more statements, each with an Effect (Allow or Deny), a list of Actions (e.g., s3:GetObject), a Resource (ARN or wildcard), and optional Conditions (e.g., ip-address restrictions, MFA present). AWS evaluates all applicable policies when a request is made. Managed policies can be AWS-managed (maintained by AWS) or customer-managed (created by you). Inline policies are embedded directly into a single user, group, or role and cannot be reused.

### Identity-Based vs Resource-Based Policies

Identity-based policies are attached to IAM principals (users, groups, roles) and specify what that principal can do. Resource-based policies are attached to resources like S3 buckets, SQS queues, or Lambda functions and specify who can access that resource. A key difference: for cross-account access, resource-based policies allow access without requiring the caller to assume a role — the calling principal retains its own permissions plus gains the permissions granted by the resource-based policy.

### AWS Security Token Service (STS)

STS provides temporary, limited-privilege credentials for IAM users or federated users. The most common API calls are AssumeRole (used by services, cross-account access, and role chaining), AssumeRoleWithSAML (for SAML-based federation), and AssumeRoleWithWebIdentity (for web identity providers like Cognito). Temporary credentials automatically expire after a configurable duration (default 1 hour, max 12 hours for role chaining). This eliminates the risk of leaked long-term credentials.

### Multi-Factor Authentication (MFA)

MFA adds a second authentication factor beyond username and password. AWS supports virtual MFA devices (apps like Google Authenticator), hardware TOTP tokens, and FIDO2 security keys. MFA can be enforced through IAM policy conditions using aws:MultiFactorAuthPresent. A common pattern is to allow users to manage their own credentials but require MFA for all other actions. MFA can also be required for sensitive operations like stopping EC2 instances or deleting S3 objects.

## Best Practices

- Never use the root account for daily operations; create individual IAM users or use IAM Identity Center for SSO.
- Follow the principle of least privilege — grant only the permissions required to perform a task.
- Use IAM roles instead of long-term access keys for applications running on AWS services.
- Enable MFA for all human users, especially the root account.
- Regularly rotate credentials and audit permissions using IAM Access Analyzer and credential reports.

## Common Interview Questions

- [ ] Explain the difference between identity-based and resource-based policies. When would you use each?
- [ ] How does IAM policy evaluation work when multiple policies apply? What happens when there is both an Allow and a Deny?
- [ ] Describe how you would set up cross-account access using IAM roles and STS.
- [ ] What is the difference between an IAM role and an IAM user? When should you prefer roles?
- [ ] How would you enforce MFA for all API calls made by IAM users?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [VPC & Networking](../core_concepts/vpc_networking.md)
- [Well-Architected Framework](../core_concepts/well_architected_framework.md)
- [Shared Responsibility Model](../core_concepts/shared_responsibility_model.md)
- [ECS](../compute/ecs.md)
