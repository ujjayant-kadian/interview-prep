# EKS (Elastic Kubernetes Service)

## Overview

Amazon Elastic Kubernetes Service (EKS) is a managed Kubernetes service that makes it easy to run Kubernetes on AWS without needing to install and operate your own Kubernetes control plane. EKS runs the Kubernetes control plane across multiple Availability Zones to ensure high availability, automatically replaces unhealthy control plane nodes, and provides automated version upgrades and patching.

EKS integrates deeply with AWS services: IAM for authentication (via aws-iam-authenticator), VPC for pod networking (via the VPC CNI plugin which assigns real VPC IP addresses to pods), ELB for load balancing, EBS and EFS for persistent storage, CloudWatch for logging and monitoring, and ECR for container images. This native integration is one of EKS's key advantages over self-managed Kubernetes.

Worker nodes can run as managed node groups (AWS handles provisioning, updating, and termination of EC2 instances), self-managed node groups (you manage the EC2 instances using your own Auto Scaling groups), or Fargate profiles (serverless — no nodes to manage at all). IAM Roles for Service Accounts (IRSA) is a critical EKS feature that lets you assign fine-grained IAM permissions to individual Kubernetes pods rather than the entire node, following the principle of least privilege.

## Key Concepts

### Managed Kubernetes Control Plane

EKS manages the Kubernetes control plane, which includes the API server (kube-apiserver), etcd (cluster state store), and other control plane components. The control plane runs across at least two AZs with auto-scaling and self-healing. EKS supports the latest Kubernetes versions and provides in-place version upgrades. The API server endpoint can be configured as public, private, or both — private-only restricts access to within the VPC.

### Node Groups

Managed node groups automate provisioning and lifecycle management of EC2 instances used as Kubernetes worker nodes. AWS handles the AMI selection (EKS-optimized AMIs), instance provisioning, registration with the cluster, and graceful draining during updates. Self-managed node groups give you full control but require you to handle AMI updates, scaling, and node registration yourself. You can run multiple node groups per cluster with different instance types for different workload profiles.

### Fargate Profiles

EKS on Fargate lets you run Kubernetes pods without managing EC2 instances. You define Fargate profiles that specify which pods should run on Fargate based on namespace and optional label selectors. Each Fargate pod runs in its own isolated micro-VM (using Firecracker), providing strong security isolation. Fargate pods get their own kernel, CPU, memory, and ENI. Limitations include no support for DaemonSets, privileged containers, or GPUs.

### IAM Roles for Service Accounts (IRSA)

IRSA allows you to associate an IAM role with a Kubernetes service account, so pods using that service account assume the role and get temporary IAM credentials. This is achieved using OpenID Connect (OIDC) federation between the EKS cluster and IAM. IRSA follows the principle of least privilege — instead of giving the entire node an IAM role (which all pods on that node would inherit), each pod gets only the permissions it needs.

## Best Practices

- Use IRSA to assign fine-grained IAM permissions to individual pods instead of using the node-level instance role.
- Use managed node groups to simplify lifecycle management and AMI updates.
- Plan your Kubernetes version upgrade strategy — EKS supports three minor versions at a time.
- Use the VPC CNI plugin for native VPC networking and ensure your VPC CIDR has enough IPs for pods.

## Common Interview Questions

- [ ] How does EKS differ from self-managed Kubernetes? What does AWS manage vs what is your responsibility?
- [ ] Explain IAM Roles for Service Accounts (IRSA). Why is it important for security?
- [ ] Compare EKS node groups: managed, self-managed, and Fargate. When would you use each?
- [ ] How does networking work in EKS? What is the VPC CNI plugin and why does it matter?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [ECS](../compute/ecs.md)
- [EC2](../compute/ec2.md)
- [IAM](../core_concepts/iam.md)
