# AWS CDK (Cloud Development Kit)

## Overview

The AWS Cloud Development Kit (CDK) is an open-source software development framework for defining cloud infrastructure in code using familiar programming languages like TypeScript, Python, Java, C#, and Go. Instead of writing YAML or JSON templates, you define infrastructure using classes and methods in your preferred language, gaining access to loops, conditionals, composition, and IDE support (autocomplete, type checking, inline documentation).

CDK introduces a three-level construct hierarchy. L1 constructs (Cfn resources) are 1:1 mappings to CloudFormation resource types — they offer full control but no abstraction. L2 constructs provide higher-level, intent-based APIs with sensible defaults (e.g., a Bucket construct that automatically configures encryption and lifecycle rules). L3 constructs (patterns) combine multiple resources into common architectural patterns (e.g., ApplicationLoadBalancedFargateService creates an ALB, ECS service, task definition, and target group in one construct).

A CDK App contains one or more Stacks, each of which maps to a CloudFormation stack. The synthesis process (cdk synth) converts your CDK code into a CloudFormation template, which is then deployed via CloudFormation. CDK also supports testing with the assertions module, which lets you write unit tests that verify the synthesized CloudFormation template contains the expected resources and configurations. The CDK CLI provides commands for bootstrapping, synthesizing, diffing, and deploying.

## Key Concepts

### Constructs (L1, L2, L3)

Constructs are the basic building blocks of CDK apps. L1 constructs (CfnBucket, CfnFunction, etc.) map directly to CloudFormation resources with no abstraction — you configure every property manually. L2 constructs (Bucket, Function, etc.) provide rich, opinionated APIs with intelligent defaults, convenience methods (e.g., bucket.grantRead(role)), and built-in validation. L3 constructs (patterns) compose multiple L2 constructs into reusable, high-level components. Most application code uses L2 constructs, dropping to L1 only when a feature is not yet supported.

### Stacks and Apps

A Stack is the unit of deployment in CDK — it maps 1:1 to a CloudFormation stack. All resources in a stack are deployed and managed together. An App is the root construct that contains one or more stacks. Stacks can reference resources in other stacks using cross-stack references, which CDK implements as CloudFormation exports and imports. You can organize stacks by lifecycle (networking, compute, application) or by environment (dev, staging, production).

### Synthesis

Synthesis (cdk synth) is the process of executing your CDK app code to produce a CloudFormation template and related assets (Lambda code, Docker images). The output is stored in the cdk.out directory as a cloud assembly. This separation between synthesis (generating the template) and deployment (executing the template via CloudFormation) enables CI/CD pipelines where the template is synthesized once and deployed to multiple environments.

### Testing with Assertions

CDK provides the aws-cdk-lib/assertions module for writing unit tests against synthesized CloudFormation templates. Template.fromStack() synthesizes a stack and returns a Template object. You can assert that the template hasResourceProperties (checking a resource exists with specific properties), resourceCountIs (counting resources of a type), and hasOutput (verifying stack outputs). Fine-grained assertions use matchers like Match.objectLike() and Match.arrayWith() for partial matching.

### CDK CLI and Bootstrapping

The CDK CLI (cdk command) provides essential workflows: cdk bootstrap provisions resources (S3 bucket, IAM roles, ECR repository) that CDK needs to deploy into an account/region. cdk synth generates the CloudFormation template. cdk diff shows the changes between deployed and local versions. cdk deploy deploys the stack via CloudFormation. cdk destroy removes the stack. Bootstrapping is a one-time operation per account-region pair.

## Best Practices

- Prefer L2 constructs over L1 for cleaner code and sensible defaults; drop to L1 only when needed.
- Write unit tests using the assertions module to verify resource configurations before deployment.
- Use cdk diff before deploying to review changes and catch unintended modifications.
- Organize stacks by lifecycle and ownership — separate networking, data, and application layers.
- Use CDK context and environment variables to parameterize stacks for different environments (dev/staging/prod).

## Common Interview Questions

- [ ] Explain the three levels of CDK constructs (L1, L2, L3). When would you use each?
- [ ] How does CDK synthesis work? What is the relationship between CDK and CloudFormation?
- [ ] How would you test CDK infrastructure code? What assertions would you write?
- [ ] Describe how you would structure a CDK project with multiple environments and shared infrastructure.
- [ ] What is CDK bootstrapping and why is it necessary?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [CloudFormation](../infrastructure_as_code/cloudformation.md)
- [ECS](../compute/ecs.md)
- [Lambda](../compute/lambda.md)
