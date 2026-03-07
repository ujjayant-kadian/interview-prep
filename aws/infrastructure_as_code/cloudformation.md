# CloudFormation

## Overview

AWS CloudFormation is the native infrastructure-as-code service that lets you model and provision AWS resources using declarative JSON or YAML templates. A CloudFormation template describes the desired state of your infrastructure — the resources to create, their configurations, and their interdependencies. CloudFormation determines the correct order of operations (using DependsOn and implicit dependency detection) and provisions resources in parallel where possible.

The core workflow revolves around stacks: you create a stack from a template, and CloudFormation provisions all described resources. To modify infrastructure, you update the stack with a revised template. Change sets let you preview the exact changes (add, modify, replace, delete) before executing them, reducing the risk of unintended modifications. Drift detection identifies resources whose actual configuration has diverged from the template definition, which can happen when someone makes manual changes in the console.

CloudFormation supports advanced features like nested stacks (stacks within stacks for modularization), cross-stack references (exporting values from one stack and importing them in another), custom resources (invoking Lambda functions for resources not natively supported), and stack policies (protecting specific resources from updates). Intrinsic functions like Ref, Fn::GetAtt, Fn::Join, Fn::Sub, and Fn::If provide dynamic value resolution within templates.

## Key Concepts

### Templates and Stacks

A template is a YAML or JSON file with sections including AWSTemplateFormatVersion, Description, Parameters (input values), Mappings (static lookup tables), Conditions (conditional resource creation), Resources (the required section defining AWS resources), and Outputs (values to expose). A stack is a running instance of a template — creating, updating, or deleting a stack affects the underlying resources. Stack operations are atomic: if any resource fails to create, CloudFormation rolls back the entire stack.

### Change Sets

A change set is a summary of proposed changes to a stack. You create a change set by submitting an updated template, and CloudFormation shows you exactly which resources will be added, modified, or deleted — and whether modifications require replacement (resource must be destroyed and recreated) or can be done in-place. You review the change set and then execute it. This is critical for production stacks where an unintended replacement could cause downtime or data loss.

### Drift Detection

Drift detection compares the actual configuration of stack resources against their expected configuration defined in the template. A resource is drifted if any of its properties differ from the expected values. Drift can occur when someone modifies a resource through the console, CLI, or another tool outside of CloudFormation. Detecting and resolving drift is important for maintaining infrastructure consistency and ensuring your templates are the source of truth.

### Nested Stacks and Cross-Stack References

Nested stacks allow you to decompose a large template into smaller, reusable components by referencing other templates as resources (AWS::CloudFormation::Stack). This promotes modularity — for example, a VPC template, a security group template, and an application template. Cross-stack references use the Export property in Outputs to share values between independent stacks. The importing stack uses Fn::ImportValue to retrieve the exported value.

### Intrinsic Functions

Intrinsic functions enable dynamic value resolution in templates. Ref returns the value of a parameter or the physical ID of a resource. Fn::GetAtt retrieves a specific attribute of a resource (e.g., an S3 bucket ARN). Fn::Sub performs string substitution with variable references. Fn::Join concatenates strings with a delimiter. Fn::If returns one of two values based on a condition. Fn::Select picks an element from a list. These functions are evaluated during deployment, not at template authoring time.

## Best Practices

- Always use change sets for stack updates in production to preview changes before applying them.
- Parameterize templates to make them reusable across environments (dev, staging, production).
- Use nested stacks or AWS CDK for large, complex infrastructures to improve modularity and maintainability.
- Enable termination protection on critical stacks to prevent accidental deletion.
- Run drift detection periodically and enforce that all changes go through CloudFormation to prevent configuration drift.

## Common Interview Questions

- [ ] What happens when a CloudFormation stack update fails? How does rollback work?
- [ ] Explain the difference between change sets and direct stack updates. Why are change sets important?
- [ ] What is drift detection and why is it necessary?
- [ ] How would you share resources between CloudFormation stacks? What are the options and trade-offs?
- [ ] Describe some CloudFormation intrinsic functions and when you would use each.

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [AWS CDK](../infrastructure_as_code/cdk.md)
- [IAM](../core_concepts/iam.md)
- [Well-Architected Framework](../core_concepts/well_architected_framework.md)
