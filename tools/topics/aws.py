"""
AWS (Amazon Web Services) interview preparation content.

Covers core services, infrastructure, compute, monitoring, streaming,
storage, networking, databases, and infrastructure-as-code topics
commonly tested in cloud engineering interviews.
"""

SECTION = {
    "base_dir": "aws",
    "title": "AWS (Amazon Web Services)",
    "description": "Core AWS services, infrastructure, and cloud concepts for engineering interviews.",
    "categories": {
        "core_concepts": {
            "title": "Core Concepts",
            "topics": [
                {
                    "filename": "iam.md",
                    "title": "IAM (Identity and Access Management)",
                    "overview": (
                        "AWS Identity and Access Management (IAM) is the service that controls "
                        "authentication and authorization across your entire AWS environment. Every "
                        "API call made to AWS is evaluated against IAM policies to determine whether "
                        "the request should be allowed or denied. IAM is a global service — users, "
                        "groups, roles, and policies you create are available across all AWS regions "
                        "without replication delays.\n\n"
                        "IAM follows the principle of least privilege: by default, all permissions "
                        "are denied, and you must explicitly grant access through policies. Policies "
                        "are JSON documents that specify Effect (Allow/Deny), Action (API calls), "
                        "Resource (ARNs), and optional Conditions. There are two major policy types: "
                        "identity-based policies (attached to users, groups, or roles) and "
                        "resource-based policies (attached directly to resources like S3 buckets or "
                        "SQS queues). When both exist, the union of permissions applies, except that "
                        "an explicit Deny always wins.\n\n"
                        "IAM roles are the preferred mechanism for granting permissions to AWS "
                        "services, applications running on EC2, and federated users. Roles use the "
                        "AWS Security Token Service (STS) to issue temporary credentials, which is "
                        "more secure than long-lived access keys. Multi-Factor Authentication (MFA) "
                        "adds a second layer of protection and can be required via IAM policy "
                        "conditions for sensitive operations."
                    ),
                    "key_concepts": [
                        (
                            "Users, Groups, and Roles",
                            "IAM users represent individual people or applications that interact "
                            "with AWS. Each user can have console access (password) and/or "
                            "programmatic access (access key ID + secret). Groups are collections "
                            "of users that share the same permissions — a user can belong to "
                            "multiple groups. Roles are identities meant to be assumed temporarily "
                            "by users, services, or external identities; they have no long-term "
                            "credentials. Instead, when a role is assumed, STS issues temporary "
                            "credentials (access key, secret, and session token) that expire."
                        ),
                        (
                            "IAM Policies",
                            "Policies are JSON documents that define permissions. A policy contains "
                            "one or more statements, each with an Effect (Allow or Deny), a list "
                            "of Actions (e.g., s3:GetObject), a Resource (ARN or wildcard), and "
                            "optional Conditions (e.g., ip-address restrictions, MFA present). "
                            "AWS evaluates all applicable policies when a request is made. Managed "
                            "policies can be AWS-managed (maintained by AWS) or customer-managed "
                            "(created by you). Inline policies are embedded directly into a single "
                            "user, group, or role and cannot be reused."
                        ),
                        (
                            "Identity-Based vs Resource-Based Policies",
                            "Identity-based policies are attached to IAM principals (users, groups, "
                            "roles) and specify what that principal can do. Resource-based policies "
                            "are attached to resources like S3 buckets, SQS queues, or Lambda "
                            "functions and specify who can access that resource. A key difference: "
                            "for cross-account access, resource-based policies allow access without "
                            "requiring the caller to assume a role — the calling principal retains "
                            "its own permissions plus gains the permissions granted by the "
                            "resource-based policy."
                        ),
                        (
                            "AWS Security Token Service (STS)",
                            "STS provides temporary, limited-privilege credentials for IAM users "
                            "or federated users. The most common API calls are AssumeRole (used by "
                            "services, cross-account access, and role chaining), "
                            "AssumeRoleWithSAML (for SAML-based federation), and "
                            "AssumeRoleWithWebIdentity (for web identity providers like Cognito). "
                            "Temporary credentials automatically expire after a configurable "
                            "duration (default 1 hour, max 12 hours for role chaining). This "
                            "eliminates the risk of leaked long-term credentials."
                        ),
                        (
                            "Multi-Factor Authentication (MFA)",
                            "MFA adds a second authentication factor beyond username and password. "
                            "AWS supports virtual MFA devices (apps like Google Authenticator), "
                            "hardware TOTP tokens, and FIDO2 security keys. MFA can be enforced "
                            "through IAM policy conditions using aws:MultiFactorAuthPresent. A "
                            "common pattern is to allow users to manage their own credentials but "
                            "require MFA for all other actions. MFA can also be required for "
                            "sensitive operations like stopping EC2 instances or deleting S3 objects."
                        ),
                    ],
                    "best_practices": [
                        "Never use the root account for daily operations; create individual IAM users or use IAM Identity Center for SSO.",
                        "Follow the principle of least privilege — grant only the permissions required to perform a task.",
                        "Use IAM roles instead of long-term access keys for applications running on AWS services.",
                        "Enable MFA for all human users, especially the root account.",
                        "Regularly rotate credentials and audit permissions using IAM Access Analyzer and credential reports.",
                    ],
                    "interview_questions": [
                        "Explain the difference between identity-based and resource-based policies. When would you use each?",
                        "How does IAM policy evaluation work when multiple policies apply? What happens when there is both an Allow and a Deny?",
                        "Describe how you would set up cross-account access using IAM roles and STS.",
                        "What is the difference between an IAM role and an IAM user? When should you prefer roles?",
                        "How would you enforce MFA for all API calls made by IAM users?",
                    ],
                    "related": [
                        ("VPC & Networking", "../core_concepts/vpc_networking.md"),
                        ("Well-Architected Framework", "../core_concepts/well_architected_framework.md"),
                        ("Shared Responsibility Model", "../core_concepts/shared_responsibility_model.md"),
                        ("ECS", "../compute/ecs.md"),
                    ],
                },
                {
                    "filename": "vpc_networking.md",
                    "title": "VPC & Networking",
                    "overview": (
                        "Amazon Virtual Private Cloud (VPC) is the foundational networking layer in "
                        "AWS. A VPC is a logically isolated virtual network that you define, spanning "
                        "all Availability Zones in a region. Within a VPC, you create subnets — each "
                        "subnet lives in a single Availability Zone and has a CIDR block that is a "
                        "subset of the VPC CIDR. Subnets are classified as public (with a route to an "
                        "internet gateway) or private (no direct internet route), and this distinction "
                        "is purely a function of routing, not an inherent subnet property.\n\n"
                        "Traffic flow within a VPC is governed by route tables, security groups, and "
                        "network ACLs (NACLs). Route tables contain rules that determine where network "
                        "traffic is directed. Security groups act as stateful firewalls at the ENI "
                        "(Elastic Network Interface) level — they evaluate rules for inbound and "
                        "outbound traffic, and return traffic is automatically allowed. NACLs operate "
                        "at the subnet level and are stateless, meaning you must explicitly allow both "
                        "inbound and outbound traffic including ephemeral ports.\n\n"
                        "For internet access, public subnets use an Internet Gateway (IGW), which "
                        "provides a target in the route table for internet-routable traffic and "
                        "performs NAT for instances with public IPs. Private subnets access the "
                        "internet through a NAT Gateway placed in a public subnet. VPC Peering "
                        "enables direct private connectivity between two VPCs (even cross-account or "
                        "cross-region) using AWS's backbone network, with no single point of failure "
                        "or bandwidth bottleneck."
                    ),
                    "key_concepts": [
                        (
                            "Subnets (Public and Private)",
                            "A subnet is a range of IP addresses in your VPC, bound to a single "
                            "Availability Zone. A public subnet has a route table entry directing "
                            "0.0.0.0/0 traffic to an Internet Gateway, and instances in it can have "
                            "public or Elastic IP addresses. A private subnet routes internet-bound "
                            "traffic through a NAT Gateway or NAT instance. Best practice is to "
                            "deploy application tiers across multiple AZs: public subnets for load "
                            "balancers, private subnets for application servers, and isolated "
                            "private subnets for databases."
                        ),
                        (
                            "Route Tables",
                            "Every subnet is associated with exactly one route table, which contains "
                            "a set of rules (routes) that determine where traffic is directed. The "
                            "most specific route wins. A default local route (matching the VPC CIDR) "
                            "allows intra-VPC communication and cannot be removed. Additional routes "
                            "can point to an IGW, NAT Gateway, VPC peering connection, VPN gateway, "
                            "transit gateway, or VPC endpoint. The main route table is the default "
                            "for subnets that are not explicitly associated with a custom table."
                        ),
                        (
                            "Security Groups vs NACLs",
                            "Security groups are stateful firewalls attached to ENIs. They only "
                            "support allow rules (no deny rules), and return traffic is automatically "
                            "permitted. You can reference other security groups as sources, enabling "
                            "patterns like 'allow traffic only from the web tier SG.' NACLs are "
                            "stateless firewalls at the subnet boundary. They support both allow and "
                            "deny rules, evaluated in order by rule number. Both inbound and outbound "
                            "rules must be defined, including ephemeral port ranges for return traffic. "
                            "NACLs are useful as a secondary defense layer and for blocking specific IPs."
                        ),
                        (
                            "Internet Gateway and NAT Gateway",
                            "An Internet Gateway (IGW) is a horizontally scaled, redundant VPC "
                            "component that enables communication between instances in a VPC and "
                            "the internet. It performs 1:1 NAT for instances with public IPs. A "
                            "NAT Gateway allows instances in private subnets to initiate outbound "
                            "connections to the internet while preventing unsolicited inbound "
                            "connections. NAT Gateways are managed by AWS, support up to 45 Gbps, "
                            "and are deployed per-AZ for high availability."
                        ),
                        (
                            "VPC Peering",
                            "VPC Peering creates a networking connection between two VPCs using "
                            "private IP addresses, as if they were in the same network. It works "
                            "cross-account and cross-region. Peering is not transitive — if VPC A "
                            "peers with VPC B and VPC B peers with VPC C, VPC A cannot reach VPC C "
                            "through VPC B. CIDR blocks must not overlap. For hub-and-spoke or "
                            "many-to-many topologies, AWS Transit Gateway is the preferred solution."
                        ),
                    ],
                    "best_practices": [
                        "Plan your CIDR ranges carefully to avoid overlaps, especially if you anticipate VPC peering or hybrid connectivity.",
                        "Deploy resources across multiple Availability Zones with separate subnets per AZ for high availability.",
                        "Use security groups as the primary firewall and NACLs as an additional defense-in-depth layer.",
                        "Place NAT Gateways in each AZ to avoid cross-AZ data transfer charges and single points of failure.",
                        "Use VPC Flow Logs for network traffic monitoring, troubleshooting, and security analysis.",
                    ],
                    "interview_questions": [
                        "What makes a subnet public vs private? How would you set up a three-tier architecture in a VPC?",
                        "Explain the difference between security groups and NACLs. Why are NACLs stateless and what does that mean in practice?",
                        "How does a NAT Gateway work and why would you place one in each Availability Zone?",
                        "What is VPC Peering and why is it not transitive? What alternative would you use for connecting many VPCs?",
                    ],
                    "related": [
                        ("IAM", "../core_concepts/iam.md"),
                        ("Elastic Load Balancing", "../networking/elb.md"),
                        ("Route 53", "../networking/route53.md"),
                        ("EC2", "../compute/ec2.md"),
                    ],
                },
                {
                    "filename": "well_architected_framework.md",
                    "title": "Well-Architected Framework",
                    "overview": (
                        "The AWS Well-Architected Framework provides a consistent approach for "
                        "evaluating cloud architectures against best practices. It was developed by "
                        "AWS Solutions Architects based on years of experience helping customers "
                        "build secure, high-performing, resilient, and efficient workloads. The "
                        "framework is organized around six pillars, each representing a fundamental "
                        "area of cloud architecture that must be addressed for a workload to be "
                        "considered well-architected.\n\n"
                        "The six pillars are: Operational Excellence (running and monitoring systems "
                        "to deliver business value), Security (protecting information and systems), "
                        "Reliability (ensuring a workload performs its intended function correctly "
                        "and consistently), Performance Efficiency (using computing resources "
                        "efficiently), Cost Optimization (avoiding unnecessary costs), and "
                        "Sustainability (minimizing environmental impact). These pillars are not "
                        "independent — there are trade-offs between them. For example, optimizing "
                        "for performance might increase cost, while optimizing for reliability might "
                        "require additional infrastructure.\n\n"
                        "AWS provides the Well-Architected Tool in the console, which allows teams "
                        "to conduct self-assessments of their workloads against the framework. The "
                        "tool generates a report identifying high-risk issues (HRIs) and provides "
                        "improvement plans with recommended actions. The framework is also extended "
                        "by domain-specific lenses (e.g., Serverless, SaaS, Machine Learning) that "
                        "add questions and best practices tailored to specific workload types."
                    ),
                    "key_concepts": [
                        (
                            "Operational Excellence",
                            "This pillar focuses on running and monitoring systems to deliver business "
                            "value and continually improving supporting processes. Key practices "
                            "include performing operations as code (infrastructure as code, automated "
                            "deployments), making frequent small reversible changes, refining "
                            "operations procedures frequently, anticipating failure through "
                            "pre-mortems and game days, and learning from operational events. "
                            "Observability through metrics, logs, and traces is essential."
                        ),
                        (
                            "Security",
                            "The Security pillar covers protecting data, systems, and assets. It "
                            "encompasses identity and access management, detection of security "
                            "events, infrastructure protection, data protection (encryption at rest "
                            "and in transit), and incident response. Key principles include applying "
                            "security at all layers, enabling traceability, automating security best "
                            "practices, protecting data in transit and at rest, and preparing for "
                            "security events."
                        ),
                        (
                            "Reliability",
                            "Reliability ensures a workload consistently performs its intended "
                            "function and recovers from failures. This includes setting up "
                            "foundations (service quotas, network topology), designing for failure "
                            "through redundancy and fault isolation, implementing change management "
                            "with monitoring and automation, and planning for failure recovery with "
                            "defined RTOs and RPOs. Key patterns include multi-AZ deployments, "
                            "health checks, auto-scaling, and automated failover."
                        ),
                        (
                            "Performance Efficiency",
                            "This pillar focuses on using computing resources efficiently to meet "
                            "requirements as demand changes. It covers selecting the right resource "
                            "types and sizes (compute, storage, database, networking), monitoring "
                            "performance to maintain efficiency, and making trade-offs to improve "
                            "performance. Key approaches include using managed services to offload "
                            "operational burden, going global with edge locations, and experimenting "
                            "with new services as they become available."
                        ),
                        (
                            "Cost Optimization",
                            "Cost Optimization avoids unnecessary spending. Practices include "
                            "implementing cloud financial management, adopting a consumption model "
                            "(paying only for what you use), measuring overall efficiency, "
                            "analyzing and attributing expenditure, and using managed services to "
                            "reduce total cost of ownership. Tools like AWS Cost Explorer, Budgets, "
                            "Reserved Instances, Savings Plans, and right-sizing recommendations "
                            "are central to this pillar."
                        ),
                        (
                            "Sustainability",
                            "The newest pillar focuses on minimizing the environmental impact of "
                            "cloud workloads. Practices include understanding your impact through "
                            "the AWS Customer Carbon Footprint Tool, establishing sustainability "
                            "goals, maximizing resource utilization (right-sizing, auto-scaling), "
                            "adopting efficient hardware and software patterns, and using managed "
                            "services that share infrastructure. Choosing the right region based on "
                            "its energy mix can also reduce carbon footprint."
                        ),
                    ],
                    "best_practices": [
                        "Conduct regular Well-Architected reviews using the AWS Well-Architected Tool to identify and track improvement areas.",
                        "Treat architecture trade-offs explicitly — document which pillars you are prioritizing and which are accepting risk.",
                        "Apply domain-specific lenses (Serverless, SaaS, Data Analytics) alongside the general framework.",
                        "Automate operational tasks and infrastructure management to improve operational excellence and reliability.",
                    ],
                    "interview_questions": [
                        "Name and briefly describe each of the six pillars of the Well-Architected Framework.",
                        "Give an example of a trade-off between two pillars and how you would handle it.",
                        "How would you design a system that prioritizes reliability? What AWS services and patterns would you use?",
                        "What is the difference between the Reliability and Performance Efficiency pillars?",
                    ],
                    "related": [
                        ("IAM", "../core_concepts/iam.md"),
                        ("Shared Responsibility Model", "../core_concepts/shared_responsibility_model.md"),
                        ("Auto Scaling", "../compute/auto_scaling.md"),
                    ],
                },
                {
                    "filename": "regions_and_azs.md",
                    "title": "Regions & Availability Zones",
                    "overview": (
                        "AWS's global infrastructure is built around Regions, Availability Zones "
                        "(AZs), and edge locations. A Region is a separate geographic area (e.g., "
                        "us-east-1 in Northern Virginia, eu-west-1 in Ireland) that contains "
                        "multiple, isolated Availability Zones. Each AZ consists of one or more "
                        "discrete data centers with redundant power, networking, and connectivity. "
                        "AZs within a Region are connected via low-latency, high-throughput, "
                        "redundant networking, making it practical to build highly available "
                        "applications that span multiple AZs.\n\n"
                        "Choosing the right Region depends on several factors: data residency and "
                        "compliance requirements (some regulations mandate data stays in a specific "
                        "country), proximity to end users (lower latency), service availability "
                        "(not all services are available in all Regions), and pricing (costs vary "
                        "by Region). Some services are global and do not require Region selection, "
                        "including IAM, Route 53, CloudFront, and AWS Organizations.\n\n"
                        "Edge locations are part of the AWS CloudFront CDN and are spread across "
                        "many more cities than Regions. They cache content close to end users to "
                        "reduce latency. Regional Edge Caches sit between CloudFront edge locations "
                        "and the origin, providing an additional caching layer for less frequently "
                        "accessed content. AWS Local Zones and Wavelength Zones extend AWS "
                        "infrastructure to the edge for ultra-low-latency use cases."
                    ),
                    "key_concepts": [
                        (
                            "Regions",
                            "An AWS Region is a physical location around the world where AWS "
                            "clusters data centers. Each Region is completely independent and "
                            "isolated from other Regions, providing fault isolation. Data is not "
                            "replicated between Regions unless you explicitly configure it (e.g., "
                            "S3 Cross-Region Replication, RDS cross-region read replicas). AWS has "
                            "over 30 launched Regions globally. Each Region has a code name (e.g., "
                            "us-west-2) and a friendly name (e.g., US West - Oregon)."
                        ),
                        (
                            "Availability Zones",
                            "Each Region contains at least three Availability Zones. An AZ is one "
                            "or more data centers with independent power, cooling, and physical "
                            "security. AZs are physically separated by a meaningful distance (up to "
                            "100 km / 60 miles) but connected with high-bandwidth, low-latency "
                            "networking. Deploying across multiple AZs is the foundation of high "
                            "availability on AWS. Services like RDS Multi-AZ, ELB, and Auto Scaling "
                            "groups are designed to distribute resources across AZs automatically."
                        ),
                        (
                            "Edge Locations",
                            "Edge locations are sites that CloudFront uses to cache copies of your "
                            "content closer to end users. There are hundreds of edge locations "
                            "globally, far more than the number of Regions. Beyond CloudFront, edge "
                            "locations are also used by AWS WAF, AWS Shield, Route 53, and "
                            "Lambda@Edge. Regional Edge Caches provide a mid-tier cache between edge "
                            "locations and the origin server, improving cache hit ratios for content "
                            "that is not popular enough to stay at the edge."
                        ),
                        (
                            "Data Residency and Compliance",
                            "AWS never moves your data between Regions without your explicit action. "
                            "This is critical for compliance with regulations like GDPR (EU), PDPA "
                            "(Singapore), and various data sovereignty laws. You can use AWS Config "
                            "rules and Service Control Policies (SCPs) to enforce that resources are "
                            "only created in approved Regions. Some regulated industries also require "
                            "specific AWS compliance programs (HIPAA, PCI-DSS, FedRAMP) which are "
                            "available in certain Regions."
                        ),
                    ],
                    "best_practices": [
                        "Design multi-AZ architectures by default for production workloads to achieve high availability.",
                        "Select Regions based on compliance requirements, latency to users, available services, and cost.",
                        "Use Service Control Policies to restrict resource creation to approved Regions.",
                        "Understand which AWS services are global vs regional and plan accordingly.",
                    ],
                    "interview_questions": [
                        "What is the difference between a Region and an Availability Zone? How many AZs does a typical Region have?",
                        "How would you design an application for high availability using multiple AZs?",
                        "What factors would you consider when choosing an AWS Region for a new workload?",
                        "Name some AWS services that are global (not Region-scoped). Why is that distinction important?",
                    ],
                    "related": [
                        ("VPC & Networking", "../core_concepts/vpc_networking.md"),
                        ("CloudFront", "../networking/cloudfront.md"),
                        ("Well-Architected Framework", "../core_concepts/well_architected_framework.md"),
                    ],
                },
                {
                    "filename": "shared_responsibility_model.md",
                    "title": "Shared Responsibility Model",
                    "overview": (
                        "The AWS Shared Responsibility Model defines the division of security and "
                        "compliance responsibilities between AWS and the customer. AWS is responsible "
                        "for the security 'of' the cloud — the physical infrastructure, hardware, "
                        "networking, and the managed services' own software. The customer is "
                        "responsible for security 'in' the cloud — configuring services securely, "
                        "managing access, encrypting data, and patching guest operating systems.\n\n"
                        "The exact split of responsibilities varies depending on the service type. "
                        "For Infrastructure services (EC2, VPC), the customer manages the guest OS, "
                        "firewall configuration, and application-level security. For Container "
                        "services (RDS, ECS), AWS manages the OS and platform, but the customer "
                        "manages network access and data. For Abstracted services (S3, DynamoDB, "
                        "Lambda), AWS handles most of the infrastructure stack, and the customer "
                        "focuses on data classification, IAM policies, and client-side encryption.\n\n"
                        "Understanding this model is critical for compliance, audit, and incident "
                        "response. For example, if an EC2 instance is compromised because the guest "
                        "OS was not patched, that is the customer's responsibility. If the underlying "
                        "hypervisor has a vulnerability, that is AWS's responsibility. AWS provides "
                        "services like AWS Config, Security Hub, GuardDuty, and Inspector to help "
                        "customers fulfill their side of the model."
                    ),
                    "key_concepts": [
                        (
                            "AWS Responsibilities (Security OF the Cloud)",
                            "AWS is responsible for protecting the infrastructure that runs all "
                            "AWS services. This includes the physical security of data centers "
                            "(biometric access, surveillance, environmental controls), the hardware "
                            "infrastructure (servers, storage, networking equipment), the software "
                            "infrastructure (host OS, virtualization layer, hypervisor), and the "
                            "global network infrastructure connecting Regions and AZs. AWS undergoes "
                            "regular third-party audits and publishes compliance reports through "
                            "AWS Artifact."
                        ),
                        (
                            "Customer Responsibilities (Security IN the Cloud)",
                            "Customers are responsible for everything they put in the cloud and how "
                            "they configure AWS services. This includes managing IAM users, roles, "
                            "and policies; configuring security groups and NACLs; encrypting data "
                            "at rest and in transit; patching guest operating systems and "
                            "applications on EC2 instances; and ensuring compliance with their own "
                            "regulatory requirements. The customer is always responsible for their "
                            "data, including classification, access control, and backup."
                        ),
                        (
                            "Infrastructure vs Container vs Abstracted Services",
                            "The responsibility split shifts depending on the service type. "
                            "Infrastructure services (EC2, EBS) give customers the most control "
                            "and the most responsibility — you manage the OS, middleware, and "
                            "application. Container services (RDS, EMR) are managed platforms where "
                            "AWS handles the OS and patching, but you configure networking and "
                            "access. Abstracted services (S3, Lambda, DynamoDB) remove almost all "
                            "infrastructure management, leaving customers responsible for data and "
                            "access control."
                        ),
                        (
                            "Compliance and Audit",
                            "AWS maintains compliance with dozens of standards (SOC 1/2/3, ISO "
                            "27001, PCI DSS, HIPAA, FedRAMP). Customers can access audit reports "
                            "through AWS Artifact. However, compliance of the customer's workload "
                            "is the customer's responsibility. AWS Config and Security Hub help "
                            "monitor compliance posture, while services like Macie (for S3 data "
                            "classification) and Inspector (for vulnerability assessment) help "
                            "customers identify gaps."
                        ),
                    ],
                    "best_practices": [
                        "Map the shared responsibility model to your specific service choices — know exactly what you are responsible for with each service.",
                        "Use managed services (RDS, ECS Fargate, Lambda) to shift more operational responsibility to AWS when appropriate.",
                        "Automate security controls (patching, configuration checks, key rotation) to reduce human error.",
                        "Use AWS Config rules, Security Hub, and GuardDuty to continuously monitor your security posture.",
                    ],
                    "interview_questions": [
                        "Explain the AWS Shared Responsibility Model. What is AWS responsible for vs the customer?",
                        "How does the responsibility model differ between EC2, RDS, and Lambda?",
                        "If a data breach occurs due to a misconfigured S3 bucket, who is responsible and why?",
                        "What AWS services help customers fulfill their side of the shared responsibility model?",
                    ],
                    "related": [
                        ("IAM", "../core_concepts/iam.md"),
                        ("Well-Architected Framework", "../core_concepts/well_architected_framework.md"),
                        ("S3", "../storage/s3.md"),
                    ],
                },
            ],
        },
        "compute": {
            "title": "Compute",
            "topics": [
                {
                    "filename": "ec2.md",
                    "title": "EC2 (Elastic Compute Cloud)",
                    "overview": (
                        "Amazon EC2 provides resizable virtual servers (instances) in the cloud, "
                        "giving you complete control over compute resources including the operating "
                        "system, networking, and storage. EC2 is the foundational compute service "
                        "in AWS, and understanding it deeply is essential because many other services "
                        "(ECS, EKS, EMR, etc.) run on EC2 under the hood. Instances are launched "
                        "from Amazon Machine Images (AMIs), which are templates containing the OS, "
                        "application server, and applications.\n\n"
                        "EC2 instance types are organized into families optimized for different "
                        "workloads: General Purpose (M, T series) for balanced compute/memory, "
                        "Compute Optimized (C series) for CPU-intensive workloads, Memory Optimized "
                        "(R, X series) for in-memory databases and caches, Storage Optimized (I, D "
                        "series) for high sequential I/O, and Accelerated Computing (P, G series) "
                        "for GPU workloads. The instance type naming convention (e.g., m5.xlarge) "
                        "encodes the family, generation, and size.\n\n"
                        "EC2 pricing models significantly impact cost: On-Demand instances charge "
                        "per second with no commitment, Reserved Instances (RIs) offer up to 72% "
                        "discount for 1 or 3-year commitments, Spot Instances offer up to 90% "
                        "discount for interruptible workloads using spare capacity, and Savings "
                        "Plans provide flexible discounts based on a commitment to a consistent "
                        "amount of usage. Understanding placement groups (cluster, spread, "
                        "partition) is also important for controlling instance placement across "
                        "the underlying hardware."
                    ),
                    "key_concepts": [
                        (
                            "Instance Types and Families",
                            "EC2 instance types determine the hardware of the host computer. Each "
                            "instance type offers different combinations of CPU, memory, storage, "
                            "and networking capacity. The naming convention follows the pattern: "
                            "family + generation + optional attributes + size (e.g., c5n.2xlarge = "
                            "Compute optimized, 5th generation, network-enhanced, 2xlarge size). "
                            "T-series instances use a CPU credit model where you accumulate credits "
                            "during low usage and spend them during bursts, making them cost-effective "
                            "for variable workloads."
                        ),
                        (
                            "Amazon Machine Images (AMIs)",
                            "An AMI is a template that contains the software configuration (OS, "
                            "application server, applications) required to launch an instance. AMIs "
                            "can be AWS-provided (Amazon Linux, Ubuntu), marketplace AMIs from "
                            "third-party vendors, or custom AMIs you create from configured "
                            "instances. AMIs are Region-specific but can be copied across Regions. "
                            "They include a block device mapping that specifies the EBS volumes to "
                            "attach at launch."
                        ),
                        (
                            "Instance Store vs EBS",
                            "Instance store provides temporary block-level storage physically "
                            "attached to the host machine. It offers very high I/O performance but "
                            "data is lost when the instance stops, terminates, or the underlying "
                            "hardware fails. EBS (Elastic Block Store) provides persistent, "
                            "network-attached block storage that persists independently from the "
                            "instance lifecycle. EBS volumes can be detached and reattached to "
                            "other instances in the same AZ. For data that must survive instance "
                            "termination, always use EBS."
                        ),
                        (
                            "Placement Groups",
                            "Placement groups influence how instances are placed on underlying "
                            "hardware. Cluster placement groups pack instances close together within "
                            "a single AZ for low-latency, high-throughput networking (ideal for HPC). "
                            "Spread placement groups place instances on distinct hardware racks, "
                            "reducing correlated failures (max 7 instances per AZ). Partition "
                            "placement groups distribute instances across logical partitions on "
                            "separate racks, useful for large distributed systems like HDFS and "
                            "Cassandra."
                        ),
                        (
                            "Pricing Models",
                            "On-Demand provides maximum flexibility with per-second billing and no "
                            "commitments. Reserved Instances (Standard and Convertible) offer "
                            "significant discounts for 1 or 3-year terms, with options for All "
                            "Upfront, Partial Upfront, or No Upfront payment. Spot Instances let "
                            "you bid on unused EC2 capacity at up to 90% discount, but AWS can "
                            "reclaim instances with a 2-minute warning. Savings Plans offer "
                            "similar discounts with more flexibility — Compute Savings Plans apply "
                            "to any EC2 instance family, region, OS, or tenancy."
                        ),
                    ],
                    "best_practices": [
                        "Right-size instances using AWS Compute Optimizer and CloudWatch metrics before committing to Reserved Instances.",
                        "Use Auto Scaling groups to maintain application availability and scale capacity based on demand.",
                        "Create custom AMIs with your application pre-configured (golden AMIs) for faster, more consistent launches.",
                        "Use Spot Instances for fault-tolerant workloads like batch processing, CI/CD, and stateless web servers.",
                        "Enable detailed monitoring (1-minute intervals) in production for better visibility and faster Auto Scaling response.",
                    ],
                    "interview_questions": [
                        "Explain the different EC2 pricing models. When would you choose Spot over Reserved Instances?",
                        "What is the difference between instance store and EBS? When would you use each?",
                        "Describe the three types of placement groups and give a use case for each.",
                        "How do T-series burstable instances work? What happens when CPU credits are exhausted?",
                        "Walk through the process of launching an EC2 instance — what decisions do you need to make?",
                    ],
                    "related": [
                        ("Auto Scaling", "../compute/auto_scaling.md"),
                        ("EBS", "../storage/ebs.md"),
                        ("VPC & Networking", "../core_concepts/vpc_networking.md"),
                        ("Elastic Load Balancing", "../networking/elb.md"),
                    ],
                },
                {
                    "filename": "ecs.md",
                    "title": "ECS (Elastic Container Service)",
                    "overview": (
                        "Amazon Elastic Container Service (ECS) is a fully managed container "
                        "orchestration service that simplifies deploying, managing, and scaling "
                        "containerized applications. ECS tightly integrates with the AWS ecosystem "
                        "— IAM for security, ALB/NLB for load balancing, CloudWatch for monitoring, "
                        "and ECR for container image storage. It is the preferred choice over EKS "
                        "when you want container orchestration without the operational complexity "
                        "of Kubernetes.\n\n"
                        "ECS has three key abstractions: Task Definitions (blueprints describing "
                        "one or more containers), Tasks (running instances of a task definition), "
                        "and Services (long-running tasks maintained at a desired count with load "
                        "balancing and deployment strategies). Task definitions specify the Docker "
                        "image, CPU/memory requirements, port mappings, environment variables, "
                        "logging configuration, IAM task role, and more.\n\n"
                        "ECS supports two launch types: EC2 and Fargate. With the EC2 launch type, "
                        "you manage the underlying EC2 instances that form the cluster, giving you "
                        "control over instance types, placement, and cost optimization through "
                        "Spot/Reserved Instances. With Fargate, AWS manages the infrastructure "
                        "entirely — you just define CPU and memory requirements per task, and AWS "
                        "handles provisioning, scaling, and patching. Fargate reduces operational "
                        "overhead but can be more expensive at scale. Service discovery via AWS "
                        "Cloud Map enables services to find each other using DNS names."
                    ),
                    "key_concepts": [
                        (
                            "Clusters",
                            "An ECS cluster is a logical grouping of tasks or services. For the EC2 "
                            "launch type, the cluster contains registered EC2 instances (container "
                            "instances) running the ECS agent. For Fargate, the cluster is purely "
                            "logical — there are no instances to manage. A cluster can contain a mix "
                            "of EC2 and Fargate tasks. Capacity Providers let you define strategies "
                            "for how tasks are distributed across EC2 Auto Scaling groups and "
                            "Fargate, enabling cost-optimized placement."
                        ),
                        (
                            "Task Definitions",
                            "A task definition is a JSON document that describes one or more "
                            "containers (up to 10) that form your application. It specifies the "
                            "Docker image to use, CPU and memory allocations, port mappings, "
                            "environment variables, logging driver (typically awslogs for "
                            "CloudWatch), IAM task execution role (for pulling images and writing "
                            "logs), IAM task role (for application-level AWS API calls), volumes, "
                            "health checks, and container dependencies. Task definitions are "
                            "versioned — each update creates a new revision."
                        ),
                        (
                            "Services",
                            "An ECS service maintains a desired number of running tasks and "
                            "integrates with load balancers for traffic distribution. Services "
                            "support rolling update deployments (configurable minimum healthy "
                            "percent and maximum percent) and blue/green deployments via "
                            "CodeDeploy. If a task fails health checks or crashes, the service "
                            "scheduler automatically replaces it. Services can be configured with "
                            "auto-scaling based on CloudWatch metrics like CPU utilization, memory "
                            "utilization, or custom application metrics."
                        ),
                        (
                            "EC2 vs Fargate Launch Types",
                            "The EC2 launch type runs containers on a cluster of EC2 instances "
                            "you manage. You control the instance type, AMI, networking mode, and "
                            "can use Spot Instances for cost savings. You are responsible for "
                            "patching, scaling, and monitoring the instances. Fargate is serverless "
                            "— you specify CPU and memory per task and AWS handles the rest. Fargate "
                            "is simpler to operate, charges per vCPU and memory per second, and is "
                            "ideal when you do not need instance-level access or want to minimize "
                            "operational burden."
                        ),
                        (
                            "Amazon ECR (Elastic Container Registry)",
                            "ECR is a fully managed Docker container registry that stores, manages, "
                            "and deploys container images. It integrates with ECS for seamless image "
                            "pulls, supports image scanning for vulnerabilities using Clair and "
                            "Amazon Inspector, and provides lifecycle policies to automatically "
                            "clean up old images. ECR supports both private repositories (default) "
                            "and public repositories (ECR Public). Images are encrypted at rest and "
                            "transfers use HTTPS."
                        ),
                    ],
                    "best_practices": [
                        "Use Fargate for new workloads unless you need GPU support, specific instance types, or cost optimization at very high scale.",
                        "Separate the task execution role (for ECS infrastructure operations) from the task role (for application permissions).",
                        "Use awslogs log driver to stream container logs to CloudWatch Logs for centralized monitoring.",
                        "Implement health checks in task definitions and ALB target groups to ensure unhealthy tasks are replaced.",
                        "Use ECS Exec for debugging — it provides interactive shell access to running containers without SSH.",
                    ],
                    "interview_questions": [
                        "Explain the ECS architecture: what are clusters, task definitions, tasks, and services?",
                        "Compare EC2 and Fargate launch types. When would you choose each?",
                        "How does ECS service auto-scaling work? What metrics would you scale on?",
                        "Describe how you would implement a blue/green deployment with ECS.",
                        "How does ECS integrate with IAM? Explain the difference between the task execution role and the task role.",
                    ],
                    "related": [
                        ("EC2", "../compute/ec2.md"),
                        ("Elastic Load Balancing", "../networking/elb.md"),
                        ("IAM", "../core_concepts/iam.md"),
                        ("CloudWatch Metrics", "../monitoring/cloudwatch_metrics.md"),
                    ],
                },
                {
                    "filename": "lambda.md",
                    "title": "AWS Lambda",
                    "overview": (
                        "AWS Lambda is a serverless compute service that runs your code in response "
                        "to events without requiring you to provision or manage servers. You upload "
                        "your code as a deployment package or container image, configure a trigger, "
                        "and Lambda handles everything else — scaling, patching, monitoring, and "
                        "high availability. Lambda supports multiple runtimes including Python, "
                        "Node.js, Java, Go, .NET, and custom runtimes via the Runtime API.\n\n"
                        "Lambda functions are invoked by events from many AWS services: API Gateway "
                        "(HTTP requests), S3 (object creation/deletion), DynamoDB Streams (table "
                        "changes), SQS (message processing), Kinesis (stream processing), SNS "
                        "(notifications), EventBridge (scheduled events and event routing), and "
                        "many more. Invocations can be synchronous (caller waits for response) or "
                        "asynchronous (event is queued, caller gets acknowledgment immediately).\n\n"
                        "Lambda scales automatically by running multiple instances of your function "
                        "in parallel. Each instance handles one request at a time. Concurrency can "
                        "be managed through reserved concurrency (guaranteed capacity for a function) "
                        "and provisioned concurrency (pre-initialized instances to avoid cold starts). "
                        "Cold starts occur when Lambda must create a new execution environment — "
                        "this involves downloading the code, starting the runtime, and running "
                        "initialization code. VPC-attached Lambda functions previously had longer "
                        "cold starts, but Hyperplane ENI improvements have reduced this significantly."
                    ),
                    "key_concepts": [
                        (
                            "Functions and Triggers",
                            "A Lambda function is your code plus its configuration (runtime, handler, "
                            "memory, timeout, environment variables, IAM execution role). The handler "
                            "is the entry point that Lambda calls when the function is invoked. "
                            "Triggers are event sources that invoke the function. Poll-based sources "
                            "(Kinesis, DynamoDB Streams, SQS) use event source mappings where Lambda "
                            "polls the source. Push-based sources (S3, SNS, API Gateway) invoke the "
                            "function directly via the Lambda Invoke API."
                        ),
                        (
                            "Lambda Layers",
                            "Layers are ZIP archives containing libraries, custom runtimes, or "
                            "other dependencies. They let you keep deployment packages small, share "
                            "common code across functions, and separate business logic from "
                            "dependencies. A function can use up to 5 layers. Layers are extracted "
                            "to the /opt directory in the execution environment. AWS provides "
                            "managed layers for common use cases. Layers are versioned and "
                            "immutable — each update creates a new version."
                        ),
                        (
                            "Concurrency and Scaling",
                            "Lambda automatically scales by creating new instances of the function. "
                            "The account has a default regional concurrency limit (typically 1,000). "
                            "Reserved concurrency sets a maximum number of concurrent instances for "
                            "a function, both capping it and guaranteeing that capacity. Provisioned "
                            "concurrency keeps a specified number of execution environments "
                            "initialized and warm, eliminating cold starts for latency-sensitive "
                            "applications. Burst concurrency allows rapid initial scaling up to "
                            "3,000 instances in supported Regions."
                        ),
                        (
                            "Cold Starts",
                            "A cold start is the latency added when Lambda creates a new execution "
                            "environment. It includes downloading the deployment package, starting "
                            "the runtime, and executing initialization code outside the handler. "
                            "Cold starts are typically 100ms-1s for interpreted languages (Python, "
                            "Node.js) and 1-10s for compiled languages (Java, .NET). Mitigation "
                            "strategies include provisioned concurrency, keeping packages small, "
                            "lazy-loading SDK clients, and choosing lighter runtimes."
                        ),
                        (
                            "VPC Configuration",
                            "Lambda functions can be configured to access resources inside a VPC "
                            "by specifying subnets and security groups. Lambda creates Hyperplane "
                            "ENIs in the specified subnets, which are shared across execution "
                            "environments. For internet access from a VPC-attached Lambda, you need "
                            "a NAT Gateway in a public subnet. To access AWS services without "
                            "internet, use VPC endpoints. VPC-attached Lambdas should be placed in "
                            "private subnets across multiple AZs."
                        ),
                    ],
                    "best_practices": [
                        "Keep functions small, single-purpose, and stateless — store state in DynamoDB, S3, or ElastiCache.",
                        "Minimize deployment package size to reduce cold start times; use layers for shared dependencies.",
                        "Set reserved concurrency to prevent a single function from consuming all available account concurrency.",
                        "Initialize SDK clients and database connections outside the handler to reuse them across warm invocations.",
                        "Use structured logging and AWS X-Ray for observability in distributed serverless architectures.",
                    ],
                    "interview_questions": [
                        "What is a cold start in Lambda and how would you mitigate it for a latency-sensitive API?",
                        "How does Lambda scaling work? What is the difference between reserved and provisioned concurrency?",
                        "Explain the different invocation models (synchronous, asynchronous, poll-based). Give an example of each.",
                        "How do you give a Lambda function access to resources in a VPC while still allowing internet access?",
                    ],
                    "related": [
                        ("Kinesis Data Streams", "../streaming/kinesis_data_streams.md"),
                        ("DynamoDB", "../databases/dynamodb.md"),
                        ("IAM", "../core_concepts/iam.md"),
                        ("CloudWatch Metrics", "../monitoring/cloudwatch_metrics.md"),
                    ],
                },
                {
                    "filename": "auto_scaling.md",
                    "title": "Auto Scaling",
                    "overview": (
                        "AWS Auto Scaling automatically adjusts compute capacity to maintain steady, "
                        "predictable performance at the lowest possible cost. The most common form "
                        "is EC2 Auto Scaling, which manages a group of EC2 instances (an Auto "
                        "Scaling Group or ASG) to ensure the right number of instances are running "
                        "to handle the application load. Auto Scaling works with Elastic Load "
                        "Balancing to distribute traffic across healthy instances.\n\n"
                        "An ASG is defined by a launch template (or launch configuration — now "
                        "legacy), which specifies the instance type, AMI, key pair, security "
                        "groups, and user data. The ASG maintains a minimum, desired, and maximum "
                        "instance count across specified subnets (typically spanning multiple AZs "
                        "for high availability). If an instance fails health checks, the ASG "
                        "terminates it and launches a replacement.\n\n"
                        "Scaling policies determine when and how the ASG changes capacity. Target "
                        "Tracking scaling adjusts capacity to keep a metric (e.g., average CPU at "
                        "50%) at a target value — this is the simplest and most recommended approach. "
                        "Step Scaling adds or removes capacity in increments based on CloudWatch "
                        "alarm thresholds. Scheduled Scaling adjusts capacity based on a time "
                        "schedule for predictable demand patterns. Predictive Scaling uses machine "
                        "learning to forecast demand and pre-provisions capacity. Cooldown periods "
                        "prevent the ASG from launching or terminating instances before previous "
                        "scaling activities take effect."
                    ),
                    "key_concepts": [
                        (
                            "Launch Templates",
                            "Launch templates are versioned specifications for launching EC2 "
                            "instances. They define the AMI, instance type, key pair, security "
                            "groups, EBS volumes, user data, IAM instance profile, and network "
                            "interfaces. Unlike the older launch configurations, templates support "
                            "versioning, multiple instance types, and Spot/On-Demand mixed "
                            "instances. You should always use launch templates over launch "
                            "configurations, which are now considered legacy."
                        ),
                        (
                            "Auto Scaling Groups (ASG)",
                            "An ASG manages a collection of EC2 instances as a logical unit. It "
                            "defines the minimum (floor), desired (target), and maximum (ceiling) "
                            "number of instances. The ASG distributes instances across AZs and "
                            "rebalances if one AZ becomes unhealthy or has fewer instances. Health "
                            "checks can be EC2 status checks (default) or ELB health checks "
                            "(recommended when behind a load balancer). The ASG replaces instances "
                            "that fail health checks automatically."
                        ),
                        (
                            "Scaling Policies",
                            "Target Tracking is the recommended policy type — you specify a target "
                            "value for a metric (e.g., 'keep average CPU at 50%') and ASG "
                            "automatically adjusts capacity. Step Scaling uses CloudWatch alarms to "
                            "trigger scaling actions in defined steps (e.g., add 2 instances when "
                            "CPU > 70%, add 4 when CPU > 90%). Simple Scaling performs a single "
                            "adjustment and waits for the cooldown period. Scheduled Scaling sets "
                            "the capacity to specific values at specific times, useful for "
                            "predictable daily or weekly patterns."
                        ),
                        (
                            "Cooldown Periods",
                            "A cooldown period is the time after a scaling activity during which "
                            "the ASG does not launch or terminate additional instances. This gives "
                            "newly launched instances time to start handling traffic and for metrics "
                            "to stabilize. The default cooldown is 300 seconds. Target tracking "
                            "policies manage their own scaling cooldowns. If scaling happens too "
                            "aggressively (thrashing), increase the cooldown period. If scaling is "
                            "too slow to react, decrease it."
                        ),
                    ],
                    "best_practices": [
                        "Use target tracking scaling policies as the default — they are simplest and handle most use cases well.",
                        "Spread ASG instances across multiple AZs for high availability and use ELB health checks.",
                        "Use mixed instance types with Spot Instances in the ASG for cost optimization of fault-tolerant workloads.",
                        "Configure proper warm-up periods so that new instances are not evaluated for scaling until they are ready to serve traffic.",
                    ],
                    "interview_questions": [
                        "What are the different types of Auto Scaling policies? When would you use each?",
                        "How does an Auto Scaling Group maintain high availability across Availability Zones?",
                        "What is the difference between a launch template and a launch configuration? Why prefer templates?",
                        "Explain the cooldown period. What problems does it solve and what happens if it is set too high or too low?",
                    ],
                    "related": [
                        ("EC2", "../compute/ec2.md"),
                        ("Elastic Load Balancing", "../networking/elb.md"),
                        ("CloudWatch Metrics", "../monitoring/cloudwatch_metrics.md"),
                    ],
                },
                {
                    "filename": "eks.md",
                    "title": "EKS (Elastic Kubernetes Service)",
                    "overview": (
                        "Amazon Elastic Kubernetes Service (EKS) is a managed Kubernetes service "
                        "that makes it easy to run Kubernetes on AWS without needing to install and "
                        "operate your own Kubernetes control plane. EKS runs the Kubernetes control "
                        "plane across multiple Availability Zones to ensure high availability, "
                        "automatically replaces unhealthy control plane nodes, and provides "
                        "automated version upgrades and patching.\n\n"
                        "EKS integrates deeply with AWS services: IAM for authentication (via "
                        "aws-iam-authenticator), VPC for pod networking (via the VPC CNI plugin "
                        "which assigns real VPC IP addresses to pods), ELB for load balancing, "
                        "EBS and EFS for persistent storage, CloudWatch for logging and monitoring, "
                        "and ECR for container images. This native integration is one of EKS's key "
                        "advantages over self-managed Kubernetes.\n\n"
                        "Worker nodes can run as managed node groups (AWS handles provisioning, "
                        "updating, and termination of EC2 instances), self-managed node groups "
                        "(you manage the EC2 instances using your own Auto Scaling groups), or "
                        "Fargate profiles (serverless — no nodes to manage at all). IAM Roles for "
                        "Service Accounts (IRSA) is a critical EKS feature that lets you assign "
                        "fine-grained IAM permissions to individual Kubernetes pods rather than "
                        "the entire node, following the principle of least privilege."
                    ),
                    "key_concepts": [
                        (
                            "Managed Kubernetes Control Plane",
                            "EKS manages the Kubernetes control plane, which includes the API server "
                            "(kube-apiserver), etcd (cluster state store), and other control plane "
                            "components. The control plane runs across at least two AZs with "
                            "auto-scaling and self-healing. EKS supports the latest Kubernetes "
                            "versions and provides in-place version upgrades. The API server "
                            "endpoint can be configured as public, private, or both — private-only "
                            "restricts access to within the VPC."
                        ),
                        (
                            "Node Groups",
                            "Managed node groups automate provisioning and lifecycle management of "
                            "EC2 instances used as Kubernetes worker nodes. AWS handles the AMI "
                            "selection (EKS-optimized AMIs), instance provisioning, registration "
                            "with the cluster, and graceful draining during updates. Self-managed "
                            "node groups give you full control but require you to handle AMI "
                            "updates, scaling, and node registration yourself. You can run multiple "
                            "node groups per cluster with different instance types for different "
                            "workload profiles."
                        ),
                        (
                            "Fargate Profiles",
                            "EKS on Fargate lets you run Kubernetes pods without managing EC2 "
                            "instances. You define Fargate profiles that specify which pods should "
                            "run on Fargate based on namespace and optional label selectors. Each "
                            "Fargate pod runs in its own isolated micro-VM (using Firecracker), "
                            "providing strong security isolation. Fargate pods get their own kernel, "
                            "CPU, memory, and ENI. Limitations include no support for DaemonSets, "
                            "privileged containers, or GPUs."
                        ),
                        (
                            "IAM Roles for Service Accounts (IRSA)",
                            "IRSA allows you to associate an IAM role with a Kubernetes service "
                            "account, so pods using that service account assume the role and get "
                            "temporary IAM credentials. This is achieved using OpenID Connect "
                            "(OIDC) federation between the EKS cluster and IAM. IRSA follows the "
                            "principle of least privilege — instead of giving the entire node an "
                            "IAM role (which all pods on that node would inherit), each pod gets "
                            "only the permissions it needs."
                        ),
                    ],
                    "best_practices": [
                        "Use IRSA to assign fine-grained IAM permissions to individual pods instead of using the node-level instance role.",
                        "Use managed node groups to simplify lifecycle management and AMI updates.",
                        "Plan your Kubernetes version upgrade strategy — EKS supports three minor versions at a time.",
                        "Use the VPC CNI plugin for native VPC networking and ensure your VPC CIDR has enough IPs for pods.",
                    ],
                    "interview_questions": [
                        "How does EKS differ from self-managed Kubernetes? What does AWS manage vs what is your responsibility?",
                        "Explain IAM Roles for Service Accounts (IRSA). Why is it important for security?",
                        "Compare EKS node groups: managed, self-managed, and Fargate. When would you use each?",
                        "How does networking work in EKS? What is the VPC CNI plugin and why does it matter?",
                    ],
                    "related": [
                        ("ECS", "../compute/ecs.md"),
                        ("EC2", "../compute/ec2.md"),
                        ("IAM", "../core_concepts/iam.md"),
                    ],
                },
            ],
        },
        "infrastructure_as_code": {
            "title": "Infrastructure as Code",
            "topics": [
                {
                    "filename": "cdk.md",
                    "title": "AWS CDK (Cloud Development Kit)",
                    "overview": (
                        "The AWS Cloud Development Kit (CDK) is an open-source software development "
                        "framework for defining cloud infrastructure in code using familiar "
                        "programming languages like TypeScript, Python, Java, C#, and Go. Instead "
                        "of writing YAML or JSON templates, you define infrastructure using classes "
                        "and methods in your preferred language, gaining access to loops, "
                        "conditionals, composition, and IDE support (autocomplete, type checking, "
                        "inline documentation).\n\n"
                        "CDK introduces a three-level construct hierarchy. L1 constructs (Cfn "
                        "resources) are 1:1 mappings to CloudFormation resource types — they offer "
                        "full control but no abstraction. L2 constructs provide higher-level, "
                        "intent-based APIs with sensible defaults (e.g., a Bucket construct that "
                        "automatically configures encryption and lifecycle rules). L3 constructs "
                        "(patterns) combine multiple resources into common architectural patterns "
                        "(e.g., ApplicationLoadBalancedFargateService creates an ALB, ECS service, "
                        "task definition, and target group in one construct).\n\n"
                        "A CDK App contains one or more Stacks, each of which maps to a "
                        "CloudFormation stack. The synthesis process (cdk synth) converts your CDK "
                        "code into a CloudFormation template, which is then deployed via "
                        "CloudFormation. CDK also supports testing with the assertions module, "
                        "which lets you write unit tests that verify the synthesized CloudFormation "
                        "template contains the expected resources and configurations. The CDK CLI "
                        "provides commands for bootstrapping, synthesizing, diffing, and deploying."
                    ),
                    "key_concepts": [
                        (
                            "Constructs (L1, L2, L3)",
                            "Constructs are the basic building blocks of CDK apps. L1 constructs "
                            "(CfnBucket, CfnFunction, etc.) map directly to CloudFormation "
                            "resources with no abstraction — you configure every property manually. "
                            "L2 constructs (Bucket, Function, etc.) provide rich, opinionated APIs "
                            "with intelligent defaults, convenience methods (e.g., "
                            "bucket.grantRead(role)), and built-in validation. L3 constructs "
                            "(patterns) compose multiple L2 constructs into reusable, high-level "
                            "components. Most application code uses L2 constructs, dropping to L1 "
                            "only when a feature is not yet supported."
                        ),
                        (
                            "Stacks and Apps",
                            "A Stack is the unit of deployment in CDK — it maps 1:1 to a "
                            "CloudFormation stack. All resources in a stack are deployed and managed "
                            "together. An App is the root construct that contains one or more stacks. "
                            "Stacks can reference resources in other stacks using cross-stack "
                            "references, which CDK implements as CloudFormation exports and imports. "
                            "You can organize stacks by lifecycle (networking, compute, application) "
                            "or by environment (dev, staging, production)."
                        ),
                        (
                            "Synthesis",
                            "Synthesis (cdk synth) is the process of executing your CDK app code "
                            "to produce a CloudFormation template and related assets (Lambda code, "
                            "Docker images). The output is stored in the cdk.out directory as a "
                            "cloud assembly. This separation between synthesis (generating the "
                            "template) and deployment (executing the template via CloudFormation) "
                            "enables CI/CD pipelines where the template is synthesized once and "
                            "deployed to multiple environments."
                        ),
                        (
                            "Testing with Assertions",
                            "CDK provides the aws-cdk-lib/assertions module for writing unit tests "
                            "against synthesized CloudFormation templates. Template.fromStack() "
                            "synthesizes a stack and returns a Template object. You can assert that "
                            "the template hasResourceProperties (checking a resource exists with "
                            "specific properties), resourceCountIs (counting resources of a type), "
                            "and hasOutput (verifying stack outputs). Fine-grained assertions use "
                            "matchers like Match.objectLike() and Match.arrayWith() for partial "
                            "matching."
                        ),
                        (
                            "CDK CLI and Bootstrapping",
                            "The CDK CLI (cdk command) provides essential workflows: cdk bootstrap "
                            "provisions resources (S3 bucket, IAM roles, ECR repository) that CDK "
                            "needs to deploy into an account/region. cdk synth generates the "
                            "CloudFormation template. cdk diff shows the changes between deployed "
                            "and local versions. cdk deploy deploys the stack via CloudFormation. "
                            "cdk destroy removes the stack. Bootstrapping is a one-time operation "
                            "per account-region pair."
                        ),
                    ],
                    "best_practices": [
                        "Prefer L2 constructs over L1 for cleaner code and sensible defaults; drop to L1 only when needed.",
                        "Write unit tests using the assertions module to verify resource configurations before deployment.",
                        "Use cdk diff before deploying to review changes and catch unintended modifications.",
                        "Organize stacks by lifecycle and ownership — separate networking, data, and application layers.",
                        "Use CDK context and environment variables to parameterize stacks for different environments (dev/staging/prod).",
                    ],
                    "interview_questions": [
                        "Explain the three levels of CDK constructs (L1, L2, L3). When would you use each?",
                        "How does CDK synthesis work? What is the relationship between CDK and CloudFormation?",
                        "How would you test CDK infrastructure code? What assertions would you write?",
                        "Describe how you would structure a CDK project with multiple environments and shared infrastructure.",
                        "What is CDK bootstrapping and why is it necessary?",
                    ],
                    "related": [
                        ("CloudFormation", "../infrastructure_as_code/cloudformation.md"),
                        ("ECS", "../compute/ecs.md"),
                        ("Lambda", "../compute/lambda.md"),
                    ],
                },
                {
                    "filename": "cloudformation.md",
                    "title": "CloudFormation",
                    "overview": (
                        "AWS CloudFormation is the native infrastructure-as-code service that lets "
                        "you model and provision AWS resources using declarative JSON or YAML "
                        "templates. A CloudFormation template describes the desired state of your "
                        "infrastructure — the resources to create, their configurations, and their "
                        "interdependencies. CloudFormation determines the correct order of "
                        "operations (using DependsOn and implicit dependency detection) and "
                        "provisions resources in parallel where possible.\n\n"
                        "The core workflow revolves around stacks: you create a stack from a "
                        "template, and CloudFormation provisions all described resources. To modify "
                        "infrastructure, you update the stack with a revised template. Change sets "
                        "let you preview the exact changes (add, modify, replace, delete) before "
                        "executing them, reducing the risk of unintended modifications. Drift "
                        "detection identifies resources whose actual configuration has diverged "
                        "from the template definition, which can happen when someone makes manual "
                        "changes in the console.\n\n"
                        "CloudFormation supports advanced features like nested stacks (stacks within "
                        "stacks for modularization), cross-stack references (exporting values from "
                        "one stack and importing them in another), custom resources (invoking Lambda "
                        "functions for resources not natively supported), and stack policies "
                        "(protecting specific resources from updates). Intrinsic functions like "
                        "Ref, Fn::GetAtt, Fn::Join, Fn::Sub, and Fn::If provide dynamic value "
                        "resolution within templates."
                    ),
                    "key_concepts": [
                        (
                            "Templates and Stacks",
                            "A template is a YAML or JSON file with sections including AWSTemplateFormatVersion, "
                            "Description, Parameters (input values), Mappings (static lookup tables), "
                            "Conditions (conditional resource creation), Resources (the required section "
                            "defining AWS resources), and Outputs (values to expose). A stack is a "
                            "running instance of a template — creating, updating, or deleting a stack "
                            "affects the underlying resources. Stack operations are atomic: if any "
                            "resource fails to create, CloudFormation rolls back the entire stack."
                        ),
                        (
                            "Change Sets",
                            "A change set is a summary of proposed changes to a stack. You create a "
                            "change set by submitting an updated template, and CloudFormation shows "
                            "you exactly which resources will be added, modified, or deleted — and "
                            "whether modifications require replacement (resource must be destroyed "
                            "and recreated) or can be done in-place. You review the change set and "
                            "then execute it. This is critical for production stacks where an "
                            "unintended replacement could cause downtime or data loss."
                        ),
                        (
                            "Drift Detection",
                            "Drift detection compares the actual configuration of stack resources "
                            "against their expected configuration defined in the template. A "
                            "resource is drifted if any of its properties differ from the expected "
                            "values. Drift can occur when someone modifies a resource through the "
                            "console, CLI, or another tool outside of CloudFormation. Detecting and "
                            "resolving drift is important for maintaining infrastructure consistency "
                            "and ensuring your templates are the source of truth."
                        ),
                        (
                            "Nested Stacks and Cross-Stack References",
                            "Nested stacks allow you to decompose a large template into smaller, "
                            "reusable components by referencing other templates as resources "
                            "(AWS::CloudFormation::Stack). This promotes modularity — for example, "
                            "a VPC template, a security group template, and an application template. "
                            "Cross-stack references use the Export property in Outputs to share "
                            "values between independent stacks. The importing stack uses "
                            "Fn::ImportValue to retrieve the exported value."
                        ),
                        (
                            "Intrinsic Functions",
                            "Intrinsic functions enable dynamic value resolution in templates. Ref "
                            "returns the value of a parameter or the physical ID of a resource. "
                            "Fn::GetAtt retrieves a specific attribute of a resource (e.g., an "
                            "S3 bucket ARN). Fn::Sub performs string substitution with variable "
                            "references. Fn::Join concatenates strings with a delimiter. Fn::If "
                            "returns one of two values based on a condition. Fn::Select picks an "
                            "element from a list. These functions are evaluated during deployment, "
                            "not at template authoring time."
                        ),
                    ],
                    "best_practices": [
                        "Always use change sets for stack updates in production to preview changes before applying them.",
                        "Parameterize templates to make them reusable across environments (dev, staging, production).",
                        "Use nested stacks or AWS CDK for large, complex infrastructures to improve modularity and maintainability.",
                        "Enable termination protection on critical stacks to prevent accidental deletion.",
                        "Run drift detection periodically and enforce that all changes go through CloudFormation to prevent configuration drift.",
                    ],
                    "interview_questions": [
                        "What happens when a CloudFormation stack update fails? How does rollback work?",
                        "Explain the difference between change sets and direct stack updates. Why are change sets important?",
                        "What is drift detection and why is it necessary?",
                        "How would you share resources between CloudFormation stacks? What are the options and trade-offs?",
                        "Describe some CloudFormation intrinsic functions and when you would use each.",
                    ],
                    "related": [
                        ("AWS CDK", "../infrastructure_as_code/cdk.md"),
                        ("IAM", "../core_concepts/iam.md"),
                        ("Well-Architected Framework", "../core_concepts/well_architected_framework.md"),
                    ],
                },
            ],
        },
        "monitoring": {
            "title": "Monitoring & Observability",
            "topics": [
                {
                    "filename": "cloudwatch_metrics.md",
                    "title": "CloudWatch Metrics",
                    "overview": (
                        "Amazon CloudWatch Metrics is the foundational monitoring service in AWS "
                        "that collects and tracks metrics — time-ordered data points representing "
                        "the behavior of your resources and applications. Every AWS service "
                        "publishes metrics to CloudWatch automatically (e.g., EC2 CPUUtilization, "
                        "ELB RequestCount, Lambda Duration), and you can publish custom metrics "
                        "from your applications using the PutMetricData API or the CloudWatch "
                        "embedded metrics format.\n\n"
                        "Metrics are organized using three dimensions: namespace (a container for "
                        "metrics, e.g., AWS/EC2, AWS/ECS), metric name (e.g., CPUUtilization), "
                        "and dimensions (name-value pairs that identify the specific resource, "
                        "e.g., InstanceId=i-1234). Statistics (Average, Sum, Minimum, Maximum, "
                        "SampleCount, percentiles) summarize the data points in a period. Standard "
                        "resolution metrics have a 1-minute period; high-resolution metrics can "
                        "have periods as low as 1 second.\n\n"
                        "CloudWatch Metric Math lets you create new time series by performing "
                        "mathematical expressions on existing metrics — for example, calculating "
                        "error rates as errors/total_requests or deriving per-instance metrics. "
                        "Anomaly detection uses machine learning to create a band of expected "
                        "values for a metric, enabling alarms that trigger when a metric is "
                        "anomalous rather than just above or below a static threshold. This is "
                        "particularly useful for metrics with daily or weekly seasonal patterns."
                    ),
                    "key_concepts": [
                        (
                            "Namespaces and Dimensions",
                            "Namespaces are containers that isolate metrics from different services "
                            "or applications. AWS services use namespaces like AWS/EC2, AWS/ECS, "
                            "AWS/Lambda. Custom metrics should use your own namespace (e.g., "
                            "MyApp/Backend). Dimensions are name-value pairs that uniquely identify "
                            "a metric. For example, CPUUtilization in the AWS/EC2 namespace is "
                            "further qualified by the InstanceId dimension. A metric is uniquely "
                            "identified by its namespace, name, and dimension combination. You can "
                            "have up to 30 dimensions per metric."
                        ),
                        (
                            "Statistics and Periods",
                            "When you retrieve metrics, you specify a period (the length of time to "
                            "aggregate data, in seconds) and a statistic. Available statistics are "
                            "Sum, Average, Minimum, Maximum, SampleCount, and percentiles (p50, p90, "
                            "p99, etc.). The right statistic depends on the metric: use Average for "
                            "CPU utilization, Sum for request counts, Maximum for latency spikes, "
                            "and p99 for tail latency analysis. Standard metrics are available at "
                            "1-minute resolution; basic monitoring for EC2 provides 5-minute "
                            "resolution."
                        ),
                        (
                            "Custom Metrics",
                            "You can publish your own metrics to CloudWatch using PutMetricData (up "
                            "to 1,000 data points per call) or the CloudWatch embedded metrics "
                            "format (which extracts metrics from structured log events). Custom "
                            "metrics support high-resolution mode (1-second granularity) for "
                            "low-latency monitoring. Common custom metrics include business KPIs "
                            "(orders per minute, revenue), application metrics (queue depth, cache "
                            "hit rate), and infrastructure metrics not provided natively."
                        ),
                        (
                            "High-Resolution Metrics",
                            "High-resolution metrics allow you to publish and retrieve data at "
                            "1-second granularity, compared to the standard 1-minute resolution. "
                            "They are published using PutMetricData with a StorageResolution of 1 "
                            "second. High-resolution metrics are useful for detecting very short "
                            "spikes or drops that would be smoothed out at 1-minute resolution. "
                            "They cost more than standard metrics and are retained at 1-second "
                            "resolution for 3 hours, then aggregated to 1-minute for 15 days, "
                            "5-minute for 63 days, and 1-hour for 455 days."
                        ),
                        (
                            "Metric Math and Anomaly Detection",
                            "Metric Math lets you compute new metrics from existing ones using "
                            "mathematical expressions. Functions include METRICS() to reference all "
                            "metrics, IF/AND/OR for conditionals, RATE for per-second rates, and "
                            "standard arithmetic operators. Anomaly Detection trains a model on "
                            "2 weeks of historical data to establish a band of expected values. "
                            "You can then create anomaly detection alarms that trigger when the "
                            "metric goes outside the expected band. The model automatically accounts "
                            "for hourly, daily, and weekly patterns."
                        ),
                    ],
                    "best_practices": [
                        "Use detailed monitoring (1-minute) for production EC2 instances and Auto Scaling groups for faster reaction to changes.",
                        "Publish custom metrics for business-level KPIs alongside infrastructure metrics for a complete view.",
                        "Use anomaly detection alarms instead of static thresholds for metrics that have natural seasonal variation.",
                        "Organize custom metrics with meaningful namespaces and dimensions to enable efficient querying and dashboarding.",
                    ],
                    "interview_questions": [
                        "Explain the structure of a CloudWatch metric: namespace, dimensions, statistics, and periods.",
                        "What is the difference between standard and high-resolution metrics? When would you use high-resolution?",
                        "How does CloudWatch Metric Math work? Give an example of computing an error rate.",
                        "Describe CloudWatch Anomaly Detection. How does it differ from a static threshold alarm?",
                        "How would you publish custom metrics from an application? What are the options?",
                    ],
                    "related": [
                        ("CloudWatch Logs & Alarms", "../monitoring/cloudwatch_logs_and_alarms.md"),
                        ("Auto Scaling", "../compute/auto_scaling.md"),
                        ("EC2", "../compute/ec2.md"),
                        ("ECS", "../compute/ecs.md"),
                    ],
                },
                {
                    "filename": "cloudwatch_logs_and_alarms.md",
                    "title": "CloudWatch Logs & Alarms",
                    "overview": (
                        "Amazon CloudWatch Logs is a fully managed log ingestion and storage "
                        "service that collects, monitors, and analyzes log data from AWS services "
                        "and your applications. Logs are organized into log groups (typically one "
                        "per application or service) and log streams (one per source, such as a "
                        "container instance or Lambda function). Log data can be retained "
                        "indefinitely (default) or for a specified retention period from 1 day to "
                        "10 years.\n\n"
                        "CloudWatch Logs provides powerful analysis capabilities. Metric filters "
                        "extract metric data from log events by matching patterns (e.g., counting "
                        "occurrences of 'ERROR' to create an error count metric). Subscription "
                        "filters stream log events in real time to destinations like Lambda, "
                        "Kinesis Data Streams, or Kinesis Data Firehose for processing. CloudWatch "
                        "Logs Insights is an interactive query language for analyzing log data — it "
                        "supports filtering, aggregation, sorting, and visualization, making it "
                        "possible to quickly investigate issues without external log analysis tools.\n\n"
                        "CloudWatch Alarms monitor metrics and trigger actions when thresholds are "
                        "breached. Metric alarms watch a single metric and trigger when it crosses "
                        "a threshold for a specified number of evaluation periods. Anomaly detection "
                        "alarms trigger when a metric falls outside an expected band. Composite "
                        "alarms combine multiple alarms using AND/OR logic to reduce alarm noise — "
                        "for example, only alerting when both CPU is high AND error rate is "
                        "elevated. Alarm actions can include SNS notifications, Auto Scaling "
                        "policies, EC2 actions, and Systems Manager OpsItems."
                    ),
                    "key_concepts": [
                        (
                            "Log Groups and Log Streams",
                            "A log group is a container for log streams that share the same "
                            "retention, monitoring, and access control settings. A log stream is "
                            "a sequence of log events from a single source (e.g., a specific "
                            "container, Lambda function invocation, or EC2 instance). Log events "
                            "have a timestamp and a message. The CloudWatch Logs agent (or the "
                            "newer CloudWatch unified agent) collects logs from EC2 instances and "
                            "on-premises servers. AWS services like Lambda, ECS, and API Gateway "
                            "send logs to CloudWatch automatically."
                        ),
                        (
                            "Metric Filters",
                            "Metric filters define patterns that CloudWatch Logs looks for in "
                            "incoming log events. When a match is found, a metric data point is "
                            "published to CloudWatch Metrics. For example, a filter pattern of "
                            "'[ERROR]' on an application log group creates a custom metric counting "
                            "errors. Filter patterns support literal string matching, JSON property "
                            "matching (e.g., { $.statusCode = 500 }), and space-delimited matching. "
                            "Metric filters are a bridge between unstructured logs and structured "
                            "metrics."
                        ),
                        (
                            "Subscription Filters",
                            "Subscription filters stream log events in real time from a log group "
                            "to a destination for processing or archival. Destinations include "
                            "Lambda functions (for custom processing), Kinesis Data Streams (for "
                            "real-time analytics), Kinesis Data Firehose (for loading into S3, "
                            "Redshift, or Elasticsearch), and CloudWatch Logs in another account "
                            "(for cross-account log aggregation). A log group can have up to two "
                            "subscription filters."
                        ),
                        (
                            "CloudWatch Logs Insights",
                            "Logs Insights provides a purpose-built query language for interactively "
                            "searching and analyzing log data. Queries use a pipe-delimited syntax: "
                            "fields extract specific fields, filter narrows results, stats computes "
                            "aggregations (count, sum, avg, min, max, percentile), sort orders "
                            "results, and limit caps output. Insights automatically discovers fields "
                            "in JSON-structured logs. It can query multiple log groups simultaneously "
                            "and visualize results as time-series graphs or tables."
                        ),
                        (
                            "Alarm Types",
                            "Metric alarms evaluate a metric against a static threshold (e.g., "
                            "CPUUtilization > 80% for 3 consecutive 5-minute periods). Anomaly "
                            "detection alarms use a machine-learned model to set dynamic thresholds "
                            "based on historical patterns. Composite alarms combine multiple child "
                            "alarms using Boolean logic (AND, OR, NOT) — they are useful for "
                            "reducing alarm fatigue by only triggering when multiple conditions "
                            "are met simultaneously. Each alarm has three states: OK, ALARM, and "
                            "INSUFFICIENT_DATA."
                        ),
                    ],
                    "best_practices": [
                        "Set appropriate log retention periods per log group — not all logs need to be retained indefinitely.",
                        "Use structured (JSON) logging to enable efficient querying with CloudWatch Logs Insights.",
                        "Create metric filters for key error patterns and business events to bridge logs and metrics.",
                        "Use composite alarms to reduce alarm noise and only alert on meaningful combinations of conditions.",
                        "Export logs to S3 for long-term archival and cost savings using subscription filters to Firehose.",
                    ],
                    "interview_questions": [
                        "Explain the relationship between log groups, log streams, and log events.",
                        "How would you create a CloudWatch alarm that fires when your application error rate exceeds 1%?",
                        "What is the difference between metric alarms, anomaly detection alarms, and composite alarms?",
                        "How do subscription filters work? What destinations are supported?",
                        "Write a CloudWatch Logs Insights query that finds the top 10 most common error messages in the last hour.",
                    ],
                    "related": [
                        ("CloudWatch Metrics", "../monitoring/cloudwatch_metrics.md"),
                        ("X-Ray", "../monitoring/xray.md"),
                        ("Kinesis Data Firehose", "../streaming/kinesis_firehose.md"),
                    ],
                },
                {
                    "filename": "xray.md",
                    "title": "AWS X-Ray",
                    "overview": (
                        "AWS X-Ray is a distributed tracing service that helps you analyze and "
                        "debug production and distributed applications. X-Ray collects data about "
                        "requests as they travel through your application, providing an end-to-end "
                        "view of how requests flow from the client through the application's "
                        "components (API Gateway, Lambda, ECS, EC2, DynamoDB, SQS, SNS, etc.). "
                        "This visibility is essential for identifying performance bottlenecks, "
                        "understanding dependencies, and troubleshooting errors in microservices "
                        "architectures.\n\n"
                        "X-Ray represents a request's journey as a trace, which is composed of "
                        "segments and subsegments. A segment records the work done by a single "
                        "service or resource, including the service name, request/response details, "
                        "and timing. Subsegments provide more granular detail about downstream "
                        "calls made within a segment — for example, a call to DynamoDB or an "
                        "external HTTP API. Together, segments and subsegments form a trace tree "
                        "that visualizes the complete request path.\n\n"
                        "X-Ray integrates natively with many AWS services. Lambda, API Gateway, "
                        "and App Runner support active tracing with a simple configuration toggle. "
                        "For ECS, EC2, and EKS workloads, you instrument your application using "
                        "the X-Ray SDK or the OpenTelemetry SDK with the X-Ray exporter, and run "
                        "the X-Ray daemon as a sidecar container. Sampling rules control the "
                        "percentage of requests traced, balancing observability with cost. The "
                        "X-Ray service map provides a visual representation of your application's "
                        "architecture and the health of each component."
                    ),
                    "key_concepts": [
                        (
                            "Traces, Segments, and Subsegments",
                            "A trace represents a single request from start to finish, identified "
                            "by a unique trace ID propagated via HTTP headers (X-Amzn-Trace-Id). "
                            "A segment is the data recorded by a single service that handled part "
                            "of the request, including service name, host, start/end time, and HTTP "
                            "request/response data. Subsegments record downstream calls made within "
                            "a segment — for example, a Lambda function calling DynamoDB creates a "
                            "subsegment for the DynamoDB call with timing, table name, and any errors."
                        ),
                        (
                            "Service Map",
                            "The service map is an automatically generated visual representation "
                            "of your application's architecture based on trace data. Each node "
                            "represents a service (identified by its segment name), and edges "
                            "represent calls between services. The map shows response time "
                            "distributions, request counts, and error rates for each node and edge. "
                            "It is invaluable for understanding the topology of a distributed "
                            "system, identifying bottleneck services, and seeing the blast radius "
                            "of failures."
                        ),
                        (
                            "Sampling Rules",
                            "Sampling rules determine which requests are traced to control cost "
                            "and overhead. The default rule traces the first request each second "
                            "(reservoir) and then 5% of subsequent requests (fixed rate). You can "
                            "create custom rules that match on URL path, HTTP method, service name, "
                            "or host, and specify a different reservoir and rate. For example, you "
                            "might trace 100% of requests to a critical endpoint and only 1% of "
                            "health check requests. Rules are evaluated in priority order."
                        ),
                        (
                            "Annotations and Metadata",
                            "Annotations are key-value pairs indexed by X-Ray for use in filter "
                            "expressions. They let you search for traces with specific "
                            "characteristics (e.g., annotation.customerId = '12345' or "
                            "annotation.paymentType = 'credit_card'). Annotations are limited to "
                            "string, number, or boolean values. Metadata is additional structured "
                            "data attached to segments or subsegments that is not indexed and "
                            "cannot be used for searching, but is visible when viewing a specific "
                            "trace — useful for debugging details like request payloads."
                        ),
                    ],
                    "best_practices": [
                        "Use annotations to tag traces with business-relevant information (user ID, tenant, feature flag) for efficient searching.",
                        "Configure sampling rules to trace all requests for critical paths and a lower percentage for high-volume, low-value endpoints.",
                        "Run the X-Ray daemon as a sidecar container in ECS and EKS for non-serverless workloads.",
                        "Combine X-Ray traces with CloudWatch Logs and Metrics for comprehensive observability (traces, logs, metrics).",
                    ],
                    "interview_questions": [
                        "What is the difference between a segment and a subsegment in X-Ray?",
                        "How would you use X-Ray to debug a slow API request in a microservices architecture?",
                        "Explain X-Ray sampling rules. Why is sampling necessary and how do you configure it?",
                        "What is the difference between X-Ray annotations and metadata? When would you use each?",
                    ],
                    "related": [
                        ("CloudWatch Metrics", "../monitoring/cloudwatch_metrics.md"),
                        ("CloudWatch Logs & Alarms", "../monitoring/cloudwatch_logs_and_alarms.md"),
                        ("Lambda", "../compute/lambda.md"),
                    ],
                },
            ],
        },
        "streaming": {
            "title": "Streaming & Messaging",
            "topics": [
                {
                    "filename": "kinesis_data_streams.md",
                    "title": "Kinesis Data Streams",
                    "overview": (
                        "Amazon Kinesis Data Streams (KDS) is a massively scalable, durable, "
                        "real-time data streaming service. It captures and stores data records in "
                        "an ordered sequence within shards, enabling real-time processing of "
                        "streaming data. Use cases include real-time analytics, log and event "
                        "data aggregation, IoT telemetry ingestion, and change data capture. KDS "
                        "is designed for scenarios where multiple consumers need to process the "
                        "same data independently and where ordering within a partition key matters.\n\n"
                        "A Kinesis data stream is composed of shards. Each shard provides 1 MB/sec "
                        "write capacity and 2 MB/sec read capacity (shared across all consumers "
                        "using the standard GetRecords API). Records are identified by a sequence "
                        "number assigned by Kinesis and are retained for a configurable period "
                        "(default 24 hours, extendable up to 365 days). Partition keys determine "
                        "which shard a record is assigned to using an MD5 hash, so records with "
                        "the same partition key always go to the same shard, preserving order.\n\n"
                        "Consumers read data from shards using the Kinesis Client Library (KCL), "
                        "AWS Lambda event source mappings, or the Kinesis Data Analytics service. "
                        "The KCL handles shard discovery, load balancing across workers, "
                        "checkpointing (tracking which records have been processed), and shard "
                        "split/merge handling. Enhanced fan-out provides dedicated 2 MB/sec "
                        "throughput per consumer per shard using HTTP/2 push, eliminating the "
                        "shared throughput limitation when you have multiple consumers."
                    ),
                    "key_concepts": [
                        (
                            "Shards",
                            "A shard is the base throughput unit of a Kinesis data stream. Each "
                            "shard supports up to 1,000 records/sec or 1 MB/sec for writes and "
                            "2 MB/sec for reads. The number of shards determines the total stream "
                            "capacity. Shards can be split (doubling capacity) or merged (halving "
                            "capacity) to adjust throughput. On-demand capacity mode automatically "
                            "manages the number of shards based on throughput, while provisioned "
                            "mode requires you to specify the shard count."
                        ),
                        (
                            "Records and Partition Keys",
                            "A record is the unit of data stored in a stream. Each record consists "
                            "of a partition key (string used to determine the shard), a sequence "
                            "number (assigned by Kinesis, unique within the shard), and a data blob "
                            "(up to 1 MB). The partition key is hashed using MD5 to map to a shard's "
                            "hash key range. Choosing good partition keys is critical: too few "
                            "distinct keys cause hot shards, while well-distributed keys ensure "
                            "even load across shards."
                        ),
                        (
                            "Consumers and KCL",
                            "The Kinesis Client Library (KCL) is a Java library (with bindings for "
                            "other languages via the MultiLangDaemon) that simplifies consuming from "
                            "Kinesis streams. KCL automatically assigns shards to workers, handles "
                            "re-sharding, and manages checkpointing via a DynamoDB table. Each shard "
                            "is processed by exactly one KCL worker at a time. Lambda can also "
                            "consume from Kinesis using event source mappings, which handle "
                            "batching, retries, and checkpointing automatically."
                        ),
                        (
                            "Enhanced Fan-Out",
                            "Enhanced fan-out provides dedicated 2 MB/sec read throughput per "
                            "registered consumer per shard, using HTTP/2 push (SubscribeToShard "
                            "API). Without enhanced fan-out, all consumers share the 2 MB/sec read "
                            "capacity of each shard using polling (GetRecords). Enhanced fan-out is "
                            "essential when you have multiple consumers that each need the full "
                            "throughput of the stream, or when you need sub-200ms delivery latency. "
                            "It costs more but eliminates read throttling between consumers."
                        ),
                        (
                            "Retention Period",
                            "Kinesis data streams retain records for a configurable period, allowing "
                            "consumers to replay data. The default retention is 24 hours, which can "
                            "be extended up to 365 days (7 days without additional cost, longer "
                            "retention at extra cost). Extended retention is useful for reprocessing "
                            "data after deploying bug fixes, onboarding new consumers, and disaster "
                            "recovery. Records within a shard are strictly ordered by sequence "
                            "number."
                        ),
                    ],
                    "best_practices": [
                        "Choose partition keys with high cardinality to distribute records evenly across shards and avoid hot shards.",
                        "Use enhanced fan-out when you have multiple consumers to avoid read throughput contention.",
                        "Monitor IteratorAge metric in CloudWatch — a growing iterator age indicates consumers are falling behind.",
                        "Use on-demand capacity mode for unpredictable or variable workloads; use provisioned mode when you can predict throughput.",
                    ],
                    "interview_questions": [
                        "What is a shard in Kinesis Data Streams? How does it relate to throughput and ordering?",
                        "How do partition keys work? What happens if you use a partition key with low cardinality?",
                        "Explain the difference between standard consumers and enhanced fan-out consumers.",
                        "How does the Kinesis Client Library handle checkpointing and shard rebalancing?",
                        "Compare Kinesis Data Streams on-demand vs provisioned capacity mode.",
                    ],
                    "related": [
                        ("Kinesis Data Firehose", "../streaming/kinesis_firehose.md"),
                        ("SQS vs Kinesis", "../streaming/sqs_vs_kinesis.md"),
                        ("Lambda", "../compute/lambda.md"),
                    ],
                },
                {
                    "filename": "kinesis_firehose.md",
                    "title": "Kinesis Data Firehose",
                    "overview": (
                        "Amazon Kinesis Data Firehose is a fully managed service for delivering "
                        "real-time streaming data to destinations such as Amazon S3, Amazon "
                        "Redshift, Amazon OpenSearch Service, Splunk, and custom HTTP endpoints. "
                        "Unlike Kinesis Data Streams, Firehose is a delivery service — you do not "
                        "need to write consumer applications or manage shards. You simply create "
                        "a delivery stream, configure the destination, and send data to it.\n\n"
                        "Firehose automatically buffers incoming data and delivers it in batches "
                        "based on buffer size (1-128 MB) and buffer interval (60-900 seconds), "
                        "whichever condition is met first. This batching is essential for efficient "
                        "delivery to destinations like S3 (which performs better with fewer, larger "
                        "files) and Redshift (which uses COPY commands for bulk loading). Firehose "
                        "scales automatically to match the throughput of incoming data.\n\n"
                        "Data transformation is a powerful Firehose feature. You can attach a "
                        "Lambda function to the delivery stream to transform records before "
                        "delivery — for example, converting JSON to Parquet/ORC for S3, enriching "
                        "records with additional data, filtering out unwanted records, or "
                        "converting formats. Firehose also supports data format conversion natively "
                        "using Apache Parquet or ORC, compressing data (gzip, Snappy, zip), and "
                        "encrypting data using KMS. Failed records can be delivered to a separate "
                        "S3 bucket for analysis."
                    ),
                    "key_concepts": [
                        (
                            "Delivery Streams",
                            "A delivery stream is the fundamental entity in Firehose. Data sources "
                            "send records to a delivery stream using the PutRecord or "
                            "PutRecordBatch API, or the data can come from Kinesis Data Streams. "
                            "The delivery stream is configured with a destination (S3, Redshift, "
                            "OpenSearch, Splunk, HTTP endpoint), buffer settings, optional "
                            "transformation, and optional backup. You do not manage shards or "
                            "partitions — Firehose automatically scales."
                        ),
                        (
                            "Destinations",
                            "Firehose supports several destinations: S3 is the most common, "
                            "delivering data as objects with configurable prefixes and partitioning. "
                            "Redshift delivery first stages data in S3 and then issues a COPY "
                            "command. OpenSearch delivers data as documents for search and "
                            "analytics. Splunk delivers data for SIEM and operational analysis. "
                            "HTTP endpoints enable custom destinations. Each destination has "
                            "specific configuration options for format, compression, and error "
                            "handling."
                        ),
                        (
                            "Buffering",
                            "Firehose buffers incoming data before delivering it to the destination. "
                            "The buffer size (1-128 MB) and buffer interval (60-900 seconds) "
                            "control when data is flushed. Whichever condition is met first triggers "
                            "delivery. For near-real-time use cases, set a lower buffer interval "
                            "(60 seconds) and a smaller buffer size. For cost-efficient batch "
                            "delivery, use larger buffers. Firehose guarantees at-least-once "
                            "delivery, so destination applications should handle potential "
                            "duplicates."
                        ),
                        (
                            "Data Transformation",
                            "Firehose can invoke a Lambda function to transform records before "
                            "delivery. The Lambda function receives a batch of records, processes "
                            "each one, and returns them with a status (Ok, Dropped, or "
                            "ProcessingFailed). Common transformations include format conversion "
                            "(e.g., CSV to JSON), data enrichment, record filtering, and "
                            "aggregation. Firehose also supports native format conversion to "
                            "Apache Parquet or ORC (using a Glue Data Catalog table schema), which "
                            "is more efficient than using Lambda for format conversion."
                        ),
                    ],
                    "best_practices": [
                        "Use native Parquet/ORC conversion for S3 destinations to reduce storage costs and improve query performance with Athena.",
                        "Set buffer size and interval based on your latency requirements — lower values for near-real-time, higher for batch efficiency.",
                        "Enable S3 backup for transformed or failed records to avoid data loss and enable debugging.",
                        "Use dynamic partitioning to organize S3 output by keys (e.g., date, region) for efficient querying.",
                    ],
                    "interview_questions": [
                        "How does Kinesis Data Firehose differ from Kinesis Data Streams? When would you use each?",
                        "Explain how Firehose buffering works. What trade-offs exist between buffer size and buffer interval?",
                        "How does data transformation with Lambda work in Firehose? What are the possible return statuses?",
                        "Describe a pipeline where Firehose delivers data to S3 in Parquet format for Athena querying.",
                    ],
                    "related": [
                        ("Kinesis Data Streams", "../streaming/kinesis_data_streams.md"),
                        ("S3", "../storage/s3.md"),
                        ("Lambda", "../compute/lambda.md"),
                    ],
                },
                {
                    "filename": "sqs_vs_kinesis.md",
                    "title": "SQS vs Kinesis",
                    "overview": (
                        "Amazon SQS (Simple Queue Service) and Amazon Kinesis Data Streams both "
                        "enable asynchronous communication between services, but they serve "
                        "fundamentally different purposes. SQS is a message queue: messages are "
                        "consumed and deleted, with each message processed by exactly one consumer "
                        "(in Standard queues, at-least-once; in FIFO queues, exactly-once). Kinesis "
                        "is a data stream: records are persisted for a retention period, multiple "
                        "consumers can read the same data independently, and records are ordered "
                        "within a shard.\n\n"
                        "SQS is the right choice when you need simple point-to-point decoupling "
                        "between producers and consumers, when messages should be processed exactly "
                        "once and then removed, and when you do not need ordering guarantees (or "
                        "only need per-group ordering with FIFO queues). SQS scales automatically "
                        "with nearly unlimited throughput for Standard queues and up to 300 "
                        "messages/sec for FIFO queues (3,000 with batching).\n\n"
                        "Kinesis is the right choice when you need real-time processing of "
                        "streaming data, when multiple consumers need to process the same records "
                        "independently, when you need strict ordering by partition key, and when "
                        "you may need to replay data. The per-shard throughput model gives you "
                        "predictable performance. Choose Kinesis for event sourcing, real-time "
                        "analytics, log aggregation, and change data capture. Choose SQS for "
                        "work queues, task distribution, request buffering, and fan-out with SNS."
                    ),
                    "key_concepts": [
                        (
                            "Message Queue vs Data Stream",
                            "A message queue (SQS) is designed for decoupling: a producer sends a "
                            "message, one consumer processes it, and the message is deleted. The "
                            "message exists solely to transfer a task. A data stream (Kinesis) is "
                            "designed for event log semantics: records are written to a stream, "
                            "persist for a retention period, and can be read by multiple consumers "
                            "at different positions. The stream is an ordered, replayable log. This "
                            "fundamental difference drives when to use each service."
                        ),
                        (
                            "Consumption Model",
                            "In SQS, consumers poll the queue, receive a batch of messages, process "
                            "them, and delete them. Visibility timeout prevents other consumers from "
                            "seeing a message while it is being processed. Dead letter queues (DLQs) "
                            "capture messages that fail processing after a maximum number of "
                            "receives. In Kinesis, consumers maintain a position in the shard "
                            "(checkpoint) and read records sequentially. Multiple consumer "
                            "applications can read the same shard independently at their own pace."
                        ),
                        (
                            "Ordering and Deduplication",
                            "SQS Standard queues provide best-effort ordering and at-least-once "
                            "delivery (possible duplicates and out-of-order messages). SQS FIFO "
                            "queues guarantee exactly-once processing and strict ordering within "
                            "message groups (MessageGroupId). Kinesis provides strict ordering "
                            "within a shard — records with the same partition key are always "
                            "ordered. However, there is no ordering guarantee across shards. "
                            "Kinesis does not deduplicate; it is the consumer's responsibility."
                        ),
                        (
                            "Scaling Model",
                            "SQS scales automatically with virtually no limits on throughput for "
                            "Standard queues. You do not provision capacity. FIFO queues have "
                            "higher throughput limits with message batching. Kinesis scales by "
                            "adding shards, each providing fixed read/write throughput. This gives "
                            "predictable performance but requires capacity planning. On-demand "
                            "mode automates shard management. The scaling model you prefer depends "
                            "on whether you need predictable throughput or hands-off scaling."
                        ),
                    ],
                    "best_practices": [
                        "Use SQS when each message should be processed once and you do not need multiple independent consumers.",
                        "Use Kinesis when you need real-time streaming, record ordering, data replay, or multiple consumers processing the same data.",
                        "For fan-out patterns, consider SNS + SQS (each subscriber gets its own queue) vs Kinesis enhanced fan-out.",
                        "Consider cost differences: SQS charges per request, Kinesis charges per shard-hour and per PUT payload unit.",
                    ],
                    "interview_questions": [
                        "When would you choose SQS over Kinesis? Give specific use cases for each.",
                        "How does the consumption model differ between SQS and Kinesis?",
                        "Explain how ordering guarantees work in SQS FIFO queues vs Kinesis Data Streams.",
                        "You need to process click-stream data from a website in real time. Would you use SQS or Kinesis? Why?",
                    ],
                    "related": [
                        ("Kinesis Data Streams", "../streaming/kinesis_data_streams.md"),
                        ("Kinesis Data Firehose", "../streaming/kinesis_firehose.md"),
                        ("Lambda", "../compute/lambda.md"),
                    ],
                },
            ],
        },
        "storage": {
            "title": "Storage",
            "topics": [
                {
                    "filename": "s3.md",
                    "title": "S3 (Simple Storage Service)",
                    "overview": (
                        "Amazon S3 is an object storage service offering industry-leading "
                        "scalability, data availability, security, and performance. S3 stores data "
                        "as objects within buckets. An object consists of a key (name), value (data, "
                        "up to 5 TB), version ID, metadata, and optional tags. Bucket names are "
                        "globally unique across all AWS accounts. S3 provides 99.999999999% "
                        "(11 nines) durability by automatically storing objects across a minimum "
                        "of three Availability Zones.\n\n"
                        "S3 offers multiple storage classes optimized for different access patterns "
                        "and cost profiles: S3 Standard for frequently accessed data, S3 Standard-IA "
                        "and S3 One Zone-IA for infrequently accessed data, S3 Glacier Instant "
                        "Retrieval, S3 Glacier Flexible Retrieval, and S3 Glacier Deep Archive for "
                        "archival data with retrieval times ranging from milliseconds to hours. S3 "
                        "Intelligent-Tiering automatically moves objects between access tiers based "
                        "on changing access patterns without performance impact.\n\n"
                        "Key features include versioning (keeping multiple variants of an object "
                        "for protection against accidental deletes), lifecycle policies (automating "
                        "transitions between storage classes and expiration), replication (cross-region "
                        "or same-region for compliance, latency, or redundancy), presigned URLs "
                        "(granting temporary access to private objects), and event notifications "
                        "(triggering Lambda, SQS, or SNS on object events). S3 supports server-side "
                        "encryption with S3-managed keys (SSE-S3), KMS-managed keys (SSE-KMS), or "
                        "customer-provided keys (SSE-C)."
                    ),
                    "key_concepts": [
                        (
                            "Buckets and Objects",
                            "A bucket is a container for objects in S3. Bucket names must be "
                            "globally unique and conform to DNS naming rules. Objects are identified "
                            "by their key (a UTF-8 string that is the full 'path' within the "
                            "bucket, e.g., 'logs/2024/01/data.json'). Although the console displays "
                            "keys with '/' as folders, S3 has a flat namespace — there are no "
                            "actual directories. Object metadata includes system metadata (Content-Type, "
                            "Content-Length, Last-Modified) and user-defined metadata. Objects can be "
                            "up to 5 TB; objects larger than 5 GB must use multipart upload."
                        ),
                        (
                            "Storage Classes",
                            "S3 Standard provides high durability, availability, and performance for "
                            "frequently accessed data. S3 Standard-IA has lower storage costs but "
                            "charges per retrieval, suited for data accessed less than once a month. "
                            "S3 One Zone-IA stores data in a single AZ at 20% lower cost but with "
                            "reduced availability. Glacier Instant Retrieval provides millisecond "
                            "access for archived data accessed once a quarter. Glacier Flexible "
                            "Retrieval offers retrieval in minutes to hours. Glacier Deep Archive "
                            "is the lowest-cost option with retrieval in 12-48 hours."
                        ),
                        (
                            "Versioning",
                            "When versioning is enabled on a bucket, S3 keeps all versions of an "
                            "object (including all writes and deletes). Deleting a versioned object "
                            "creates a delete marker rather than actually removing the data. You "
                            "can restore previous versions to recover from accidental deletes or "
                            "overwrites. Versioning, combined with MFA Delete (requiring MFA to "
                            "delete versions or change versioning state), provides strong "
                            "protection against data loss."
                        ),
                        (
                            "Lifecycle Policies",
                            "Lifecycle policies automate the management of objects over their "
                            "lifetime. Transition actions move objects between storage classes "
                            "(e.g., move to Standard-IA after 30 days, Glacier after 90 days). "
                            "Expiration actions delete objects after a specified period. Policies "
                            "can apply to all objects in a bucket, objects matching a prefix, or "
                            "objects matching tags. For versioned buckets, you can set separate "
                            "rules for current and noncurrent versions."
                        ),
                        (
                            "Presigned URLs",
                            "Presigned URLs grant temporary access to private S3 objects without "
                            "requiring the requester to have AWS credentials. You generate a "
                            "presigned URL using your credentials, specifying the bucket, key, "
                            "HTTP method (GET for download, PUT for upload), and expiration time. "
                            "The URL embeds your credentials and a signature. This is commonly used "
                            "for direct client uploads to S3, sharing private files, and generating "
                            "temporary download links."
                        ),
                    ],
                    "best_practices": [
                        "Enable versioning on buckets containing critical data to protect against accidental deletes and overwrites.",
                        "Use lifecycle policies to automatically transition objects to cheaper storage classes as they age.",
                        "Block all public access by default using S3 Block Public Access settings and bucket policies.",
                        "Use S3 Intelligent-Tiering for data with unknown or changing access patterns to optimize cost automatically.",
                        "Enable server-side encryption (SSE-S3 or SSE-KMS) for all buckets as a baseline security measure.",
                    ],
                    "interview_questions": [
                        "Describe the S3 storage classes. How would you choose between them for a data lake?",
                        "How does S3 versioning work? What happens when you delete an object in a versioned bucket?",
                        "Explain S3 lifecycle policies. Design a policy for a log storage use case.",
                        "What is a presigned URL? How would you use it for secure file uploads from a web application?",
                        "How does S3 achieve 11 nines of durability?",
                    ],
                    "related": [
                        ("EBS", "../storage/ebs.md"),
                        ("Kinesis Data Firehose", "../streaming/kinesis_firehose.md"),
                        ("CloudFront", "../networking/cloudfront.md"),
                        ("IAM", "../core_concepts/iam.md"),
                    ],
                },
                {
                    "filename": "ebs.md",
                    "title": "EBS (Elastic Block Store)",
                    "overview": (
                        "Amazon Elastic Block Store (EBS) provides persistent block-level storage "
                        "volumes for use with EC2 instances. An EBS volume behaves like a raw, "
                        "unformatted block device that you can mount as a file system or use as a "
                        "raw block device. EBS volumes are automatically replicated within their "
                        "Availability Zone to protect against hardware failure. They persist "
                        "independently from the EC2 instance lifecycle, meaning data survives "
                        "instance stops and terminations (unless the DeleteOnTermination flag is "
                        "set).\n\n"
                        "EBS offers several volume types optimized for different performance "
                        "characteristics and cost profiles. General Purpose SSD (gp3/gp2) provides "
                        "a balance of price and performance for most workloads. Provisioned IOPS "
                        "SSD (io2/io1) delivers sustained high IOPS for databases and I/O-intensive "
                        "applications. Throughput Optimized HDD (st1) provides low-cost magnetic "
                        "storage for large, sequential workloads. Cold HDD (sc1) is the lowest-cost "
                        "option for infrequently accessed data.\n\n"
                        "EBS snapshots are point-in-time copies of volumes stored in S3 "
                        "(managed by AWS, not visible in your S3 buckets). Snapshots are "
                        "incremental — only the blocks that have changed since the last snapshot "
                        "are stored. You can create new volumes from snapshots in any AZ within "
                        "the same Region, copy snapshots across Regions, and share snapshots with "
                        "other AWS accounts. EBS encryption uses AWS KMS to encrypt volumes, "
                        "snapshots, and data in transit between the instance and the volume, with "
                        "minimal impact on performance."
                    ),
                    "key_concepts": [
                        (
                            "Volume Types",
                            "gp3 is the latest General Purpose SSD, providing a baseline of 3,000 "
                            "IOPS and 125 MB/s throughput regardless of size, with the ability to "
                            "provision up to 16,000 IOPS and 1,000 MB/s independently. gp2 provides "
                            "burst IOPS based on volume size (3 IOPS per GB, max 16,000). io2 Block "
                            "Express delivers up to 256,000 IOPS and 4,000 MB/s for the most "
                            "demanding databases. st1 provides up to 500 MB/s throughput for "
                            "sequential workloads like data warehouses and log processing. sc1 "
                            "provides up to 250 MB/s for the lowest-cost cold storage."
                        ),
                        (
                            "Snapshots",
                            "EBS snapshots are incremental backups stored in AWS-managed S3. The "
                            "first snapshot copies all data; subsequent snapshots only copy changed "
                            "blocks. Despite being incremental, any single snapshot contains "
                            "everything needed to restore the volume — you can delete older "
                            "snapshots without affecting newer ones. Snapshots can be used to "
                            "create new volumes in any AZ, copy volumes across AZs or Regions, "
                            "and migrate encrypted volumes to different KMS keys."
                        ),
                        (
                            "Encryption",
                            "EBS encryption provides at-rest and in-transit encryption for volumes "
                            "and snapshots using AES-256 and AWS KMS keys. When you create an "
                            "encrypted volume, all data on the volume, all snapshots taken from it, "
                            "and all volumes created from those snapshots are encrypted. You can "
                            "use the default aws/ebs key or a customer-managed KMS key. Encryption "
                            "is handled transparently by EC2 with negligible performance impact. "
                            "You can set an account-level default to encrypt all new volumes."
                        ),
                        (
                            "IOPS and Throughput",
                            "IOPS (Input/Output Operations Per Second) measures random read/write "
                            "performance, critical for databases. Throughput (MB/s) measures "
                            "sequential read/write performance, important for big data and streaming "
                            "workloads. gp3 decouples IOPS and throughput from volume size, letting "
                            "you provision exactly what you need. The maximum IOPS also depends on "
                            "the EC2 instance type — the instance must support enough EBS bandwidth "
                            "to fully utilize the volume's provisioned IOPS and throughput."
                        ),
                    ],
                    "best_practices": [
                        "Use gp3 instead of gp2 for most workloads — gp3 provides better price-performance with independently configurable IOPS and throughput.",
                        "Create regular EBS snapshots and consider using Amazon Data Lifecycle Manager to automate snapshot schedules.",
                        "Enable encryption by default at the account level so all new volumes are encrypted automatically.",
                        "Right-size volumes based on both capacity and performance needs — monitor IOPS and throughput usage with CloudWatch.",
                    ],
                    "interview_questions": [
                        "Compare the EBS volume types (gp3, io2, st1, sc1). When would you use each?",
                        "How do EBS snapshots work? Why are they incremental and what does that mean for deleting old snapshots?",
                        "Explain EBS encryption. What is encrypted and what key management options exist?",
                        "What is the difference between instance store and EBS? When would you choose instance store?",
                    ],
                    "related": [
                        ("EC2", "../compute/ec2.md"),
                        ("S3", "../storage/s3.md"),
                        ("EFS", "../storage/efs.md"),
                    ],
                },
                {
                    "filename": "efs.md",
                    "title": "EFS (Elastic File System)",
                    "overview": (
                        "Amazon Elastic File System (EFS) provides a fully managed, elastic, shared "
                        "file system that can be mounted concurrently by thousands of EC2 instances, "
                        "ECS containers, Lambda functions, and on-premises servers. Unlike EBS, "
                        "which is a block device attached to a single instance, EFS provides a "
                        "POSIX-compliant file system interface with standard file system semantics "
                        "(directories, permissions, locks), making it suitable for workloads that "
                        "require shared storage.\n\n"
                        "EFS automatically grows and shrinks as you add and remove files, so you "
                        "never need to provision storage capacity. It stores data redundantly "
                        "across multiple AZs within a Region for durability and availability. "
                        "Mount targets are created in each AZ's subnet, and clients connect "
                        "through these mount targets using the NFS v4.1 protocol. EFS supports "
                        "two performance modes: General Purpose (default, low latency) and Max I/O "
                        "(higher aggregate throughput for highly parallel workloads).\n\n"
                        "EFS offers two throughput modes: Bursting (throughput scales with file "
                        "system size) and Provisioned (you specify throughput independent of "
                        "size). Storage classes include Standard (frequently accessed), Infrequent "
                        "Access (IA), and Archive, with lifecycle policies to automatically move "
                        "files between classes. EFS access points simplify managing application "
                        "access by enforcing a specific POSIX user/group, root directory, and "
                        "permissions — useful for containerized applications and Lambda functions."
                    ),
                    "key_concepts": [
                        (
                            "File Systems and Mount Targets",
                            "An EFS file system is the primary resource — it stores your data and "
                            "metadata. Mount targets are the network access points for the file "
                            "system, created in one or more AZ subnets. Each mount target has an "
                            "IP address and DNS name. EC2 instances mount the file system using the "
                            "NFS protocol via the mount target in their AZ. For high availability, "
                            "create mount targets in all AZs where you have instances. Security "
                            "groups on mount targets control which instances can connect."
                        ),
                        (
                            "Performance Modes",
                            "General Purpose mode provides the lowest latency and is suitable for "
                            "most workloads (web serving, content management, home directories). "
                            "It supports up to 35,000 IOPS. Max I/O mode supports higher levels of "
                            "aggregate throughput and IOPS at the cost of slightly higher latency. "
                            "It is designed for highly parallel big data and media processing "
                            "workloads that need to maximize total throughput across many clients. "
                            "Elastic Throughput is a newer mode that automatically scales throughput "
                            "based on workload needs."
                        ),
                        (
                            "Throughput Modes",
                            "Bursting Throughput provides a baseline throughput proportional to the "
                            "file system size (50 KB/s per GB), with the ability to burst to higher "
                            "levels using burst credits. Small file systems (< 1 TB) get a minimum "
                            "burst throughput of 100 MB/s. Provisioned Throughput lets you specify "
                            "the throughput independent of the file system size, useful when you "
                            "need consistently high throughput with a small amount of stored data. "
                            "Elastic Throughput automatically scales up to the needed throughput "
                            "and you pay only for what you use."
                        ),
                        (
                            "Access Points",
                            "EFS access points are application-specific entry points that enforce "
                            "a POSIX user identity (UID/GID), a root directory path, and optional "
                            "directory creation permissions. They simplify shared file system access "
                            "for multiple applications by isolating each application to its own "
                            "directory with its own identity, without requiring coordination between "
                            "applications. Access points are particularly useful with ECS and Lambda, "
                            "where you can map a container or function to a specific access point."
                        ),
                    ],
                    "best_practices": [
                        "Use EFS lifecycle policies to automatically move infrequently accessed files to IA storage for cost savings.",
                        "Create mount targets in all AZs where your compute resources run for high availability and low latency.",
                        "Use access points to enforce per-application isolation on shared file systems.",
                        "Choose the appropriate throughput mode — Elastic Throughput is often the best default for variable workloads.",
                    ],
                    "interview_questions": [
                        "Compare EFS, EBS, and S3. When would you use each for storage?",
                        "How does EFS achieve high availability and durability?",
                        "Explain the difference between EFS performance modes and throughput modes.",
                        "What are EFS access points and how do they simplify multi-tenant or multi-application access?",
                    ],
                    "related": [
                        ("EBS", "../storage/ebs.md"),
                        ("S3", "../storage/s3.md"),
                        ("ECS", "../compute/ecs.md"),
                    ],
                },
            ],
        },
        "networking": {
            "title": "Networking",
            "topics": [
                {
                    "filename": "elb.md",
                    "title": "Elastic Load Balancing",
                    "overview": (
                        "Elastic Load Balancing (ELB) automatically distributes incoming "
                        "application traffic across multiple targets — EC2 instances, containers, "
                        "IP addresses, and Lambda functions — in one or more Availability Zones. "
                        "It increases the fault tolerance of your application by detecting unhealthy "
                        "targets and routing traffic only to healthy ones. ELB scales automatically "
                        "to handle incoming traffic and integrates with Auto Scaling, ACM (for SSL), "
                        "and WAF (for web application security).\n\n"
                        "AWS offers three types of load balancers. The Application Load Balancer "
                        "(ALB) operates at Layer 7 (HTTP/HTTPS) and provides advanced request "
                        "routing based on URL path, host header, query strings, and HTTP methods. "
                        "It supports WebSockets, HTTP/2, gRPC, and server-side TLS termination. "
                        "The Network Load Balancer (NLB) operates at Layer 4 (TCP/UDP/TLS) and is "
                        "designed for ultra-high performance — it can handle millions of requests "
                        "per second with ultra-low latency. NLB also provides a static IP per AZ "
                        "and supports Elastic IP association.\n\n"
                        "Both ALB and NLB use target groups to route requests to registered "
                        "targets. Health checks verify target availability at configurable "
                        "intervals. Sticky sessions (session affinity) can bind a user's requests "
                        "to a specific target for the duration of a session, useful for stateful "
                        "applications. The Classic Load Balancer (CLB) is the legacy option that "
                        "operates at both Layer 4 and Layer 7 but lacks the advanced features "
                        "of ALB and NLB — new applications should use ALB or NLB."
                    ),
                    "key_concepts": [
                        (
                            "Application Load Balancer (ALB) - Layer 7",
                            "ALB operates at the HTTP/HTTPS layer, inspecting request content to "
                            "make routing decisions. It supports path-based routing (e.g., /api/* "
                            "to one target group, /static/* to another), host-based routing "
                            "(different domains to different targets), and query-string/header-based "
                            "routing. ALB terminates TLS connections and can use ACM certificates. "
                            "It supports authentication via Cognito or OIDC providers. ALB is the "
                            "default choice for web applications, microservices, and containerized "
                            "workloads."
                        ),
                        (
                            "Network Load Balancer (NLB) - Layer 4",
                            "NLB operates at the TCP/UDP layer and is designed for extreme "
                            "performance. It can handle millions of connections per second with "
                            "sub-millisecond latency. NLB preserves the source IP address (unlike "
                            "ALB, which sees the ALB's IP and adds X-Forwarded-For). Each NLB "
                            "gets a static IP per AZ and can use Elastic IPs, making it suitable "
                            "for applications that need whitelisting by IP. NLB is ideal for "
                            "TCP-based workloads, real-time gaming, IoT, and as a frontend for "
                            "API Gateway private integrations."
                        ),
                        (
                            "Target Groups",
                            "A target group routes requests to one or more registered targets using "
                            "a specified protocol and port. Targets can be EC2 instances, IP "
                            "addresses, Lambda functions (ALB only), or other ALBs. Each target "
                            "group has health check settings that determine whether a target is "
                            "healthy and should receive traffic. ALB and NLB can route to multiple "
                            "target groups with weighted routing, enabling blue/green and canary "
                            "deployments."
                        ),
                        (
                            "Health Checks",
                            "Health checks are periodic requests sent to targets to verify "
                            "availability. Configuration includes the protocol (HTTP, HTTPS, TCP), "
                            "path (for HTTP/HTTPS), port, interval (seconds between checks), "
                            "timeout, healthy/unhealthy threshold (number of consecutive successes "
                            "or failures to change state), and success codes (for HTTP). Unhealthy "
                            "targets stop receiving traffic until they pass health checks again. "
                            "For ECS tasks behind an ALB, the health check should hit a "
                            "lightweight endpoint to minimize resource consumption."
                        ),
                        (
                            "Sticky Sessions",
                            "Sticky sessions (session affinity) route requests from the same client "
                            "to the same target. ALB uses application-based cookies "
                            "(AWSALBAPP/custom cookie name) or duration-based cookies (AWSALB). "
                            "NLB provides sticky sessions based on source IP. Sticky sessions are "
                            "useful for stateful applications that store session data locally, but "
                            "they can cause uneven load distribution. The preferred approach is to "
                            "make applications stateless by storing session data in ElastiCache or "
                            "DynamoDB."
                        ),
                    ],
                    "best_practices": [
                        "Use ALB for HTTP/HTTPS workloads that need content-based routing; use NLB for TCP/UDP workloads that need extreme performance.",
                        "Enable cross-zone load balancing to distribute traffic evenly across targets in all AZs.",
                        "Configure health checks with appropriate intervals and thresholds to balance between rapid detection and stability.",
                        "Use connection draining (deregistration delay) to allow in-flight requests to complete before removing targets.",
                    ],
                    "interview_questions": [
                        "What are the differences between ALB and NLB? When would you choose one over the other?",
                        "How do health checks work in ELB? What happens when a target becomes unhealthy?",
                        "Explain how ALB path-based and host-based routing work. Give an example architecture.",
                        "What are sticky sessions? When are they useful and what are the downsides?",
                    ],
                    "related": [
                        ("EC2", "../compute/ec2.md"),
                        ("ECS", "../compute/ecs.md"),
                        ("Auto Scaling", "../compute/auto_scaling.md"),
                        ("VPC & Networking", "../core_concepts/vpc_networking.md"),
                    ],
                },
                {
                    "filename": "route53.md",
                    "title": "Route 53",
                    "overview": (
                        "Amazon Route 53 is a highly available and scalable DNS (Domain Name "
                        "System) web service. It serves three main functions: domain registration "
                        "(purchasing and managing domain names), DNS routing (translating domain "
                        "names to IP addresses or other AWS resources), and health checking "
                        "(monitoring the health of resources and triggering DNS failover). Route 53 "
                        "is named after port 53, the traditional port for DNS traffic.\n\n"
                        "Route 53 uses hosted zones to manage DNS records for a domain. A public "
                        "hosted zone contains records that determine how traffic is routed on the "
                        "internet. A private hosted zone contains records that determine how "
                        "traffic is routed within one or more VPCs. DNS records (A, AAAA, CNAME, "
                        "MX, TXT, NS, SOA, etc.) map domain names to values. Route 53 also "
                        "supports alias records, which are a Route 53-specific extension that maps "
                        "to AWS resources (ALB, CloudFront, S3 websites, etc.) without CNAME "
                        "limitations and at no additional charge for queries.\n\n"
                        "Route 53 provides several routing policies for sophisticated traffic "
                        "management: Simple (single resource), Weighted (distribute traffic by "
                        "percentage), Latency-based (route to the lowest-latency region), Failover "
                        "(active-passive with health checks), Geolocation (route based on user "
                        "location), Geoproximity (route based on geographic distance with bias), "
                        "and Multivalue Answer (return multiple healthy targets). Health checks "
                        "monitor endpoint health and can trigger automatic DNS failover."
                    ),
                    "key_concepts": [
                        (
                            "Hosted Zones",
                            "A hosted zone is a container for DNS records for a domain. A public "
                            "hosted zone routes traffic from the internet. A private hosted zone "
                            "routes traffic within associated VPCs — it is not resolvable from the "
                            "internet. When you register a domain with Route 53 or transfer it, "
                            "a public hosted zone is created automatically. Each hosted zone has "
                            "NS (name server) and SOA (start of authority) records. You are charged "
                            "per hosted zone per month and per DNS query."
                        ),
                        (
                            "Record Types",
                            "A records map a domain to an IPv4 address. AAAA records map to IPv6. "
                            "CNAME records create an alias from one domain to another (cannot be "
                            "used at the zone apex). Alias records are Route 53-specific and can "
                            "point to AWS resources like ALB, CloudFront, S3 website, and another "
                            "Route 53 record — they work at the zone apex and are free for AWS "
                            "resource queries. MX records specify mail servers. TXT records contain "
                            "text data for verification. NS records delegate a subdomain to other "
                            "name servers."
                        ),
                        (
                            "Routing Policies",
                            "Simple routing returns a single record value (or multiple values, "
                            "returned in random order). Weighted routing distributes traffic across "
                            "resources in proportions you specify (e.g., 70/30). Latency-based "
                            "routing sends traffic to the region with the lowest latency for the "
                            "user. Failover routing uses health checks to route traffic to a "
                            "primary resource and automatically fail over to a secondary. "
                            "Geolocation routing directs traffic based on the user's geographic "
                            "location (continent, country, or US state)."
                        ),
                        (
                            "Health Checks and DNS Failover",
                            "Route 53 health checks monitor endpoints by sending requests at "
                            "regular intervals (10 or 30 seconds) from multiple locations globally. "
                            "A health check can monitor an endpoint by IP or domain name, monitor "
                            "the status of other health checks (calculated health check), or "
                            "monitor a CloudWatch alarm state. When a health check fails, Route 53 "
                            "stops including the associated record in DNS responses. Combined with "
                            "failover routing, this enables automatic DNS failover to standby "
                            "resources."
                        ),
                    ],
                    "best_practices": [
                        "Use alias records instead of CNAME records when pointing to AWS resources — they work at the zone apex and are free.",
                        "Configure health checks for all routing policies that support them to enable automatic failover.",
                        "Use latency-based routing for multi-region deployments to direct users to the nearest Region.",
                        "Set appropriate TTL values — lower TTLs enable faster failover but increase DNS query volume and cost.",
                    ],
                    "interview_questions": [
                        "What is the difference between a CNAME record and an alias record in Route 53?",
                        "Describe the Route 53 routing policies. When would you use latency-based vs geolocation routing?",
                        "How does Route 53 health checking and DNS failover work? Design a failover architecture.",
                        "Explain the difference between a public and private hosted zone.",
                    ],
                    "related": [
                        ("CloudFront", "../networking/cloudfront.md"),
                        ("Elastic Load Balancing", "../networking/elb.md"),
                        ("VPC & Networking", "../core_concepts/vpc_networking.md"),
                    ],
                },
                {
                    "filename": "cloudfront.md",
                    "title": "CloudFront",
                    "overview": (
                        "Amazon CloudFront is a global content delivery network (CDN) service that "
                        "accelerates delivery of websites, APIs, video content, and other web "
                        "assets. CloudFront delivers content through a worldwide network of edge "
                        "locations. When a user requests content, the request is routed to the "
                        "edge location with the lowest latency, so content is served from the "
                        "location closest to the user. If the content is not at the edge, "
                        "CloudFront retrieves it from the origin and caches it.\n\n"
                        "A CloudFront distribution is the configuration entity that tells "
                        "CloudFront where to get the content (origins) and how to deliver it "
                        "(cache behaviors). Origins can be S3 buckets, ALBs, NLBs, EC2 instances, "
                        "API Gateway APIs, or any HTTP server. Cache behaviors define URL path "
                        "patterns and how CloudFront handles requests matching those patterns — "
                        "including which origin to use, whether to forward query strings, headers, "
                        "or cookies, TTL settings, and whether to require HTTPS.\n\n"
                        "CloudFront supports Origin Access Control (OAC) to restrict S3 access so "
                        "content can only be accessed through CloudFront, not directly from S3. "
                        "Lambda@Edge and CloudFront Functions let you run code at edge locations "
                        "to customize content delivery — for example, modifying request/response "
                        "headers, URL rewriting, A/B testing, authentication at the edge, or "
                        "generating responses without going to the origin. CloudFront integrates "
                        "with AWS WAF for web application firewall protection and AWS Shield for "
                        "DDoS protection."
                    ),
                    "key_concepts": [
                        (
                            "Distributions and Origins",
                            "A distribution is the CloudFront configuration that maps domain names "
                            "to origins. It defines one or more origins (where CloudFront fetches "
                            "content from) and cache behaviors (rules for how to handle requests). "
                            "Origins can be S3 buckets, HTTP servers, ALBs, or Media Services. "
                            "Origin groups provide origin failover — if the primary origin returns "
                            "an error, CloudFront automatically routes to a secondary origin. "
                            "Each distribution gets a CloudFront domain name (d1234.cloudfront.net) "
                            "and can be associated with custom domain names via CNAME records."
                        ),
                        (
                            "Cache Behaviors",
                            "Cache behaviors control how CloudFront processes requests for different "
                            "URL patterns. Each distribution has a default behavior (matching all "
                            "paths) and can have additional behaviors for specific path patterns "
                            "(e.g., /api/*, /images/*). Behaviors specify the origin, viewer "
                            "protocol policy (HTTP/HTTPS/redirect), allowed HTTP methods, cache "
                            "policy (what to include in the cache key), and origin request policy "
                            "(what to forward to the origin). Cache policies control TTLs and which "
                            "headers, cookies, and query strings are included in the cache key."
                        ),
                        (
                            "Origin Access Control (OAC)",
                            "OAC restricts access to S3 origins so content can only be accessed "
                            "through CloudFront, not by directly accessing the S3 URL. You create "
                            "an OAC configuration, associate it with the CloudFront distribution, "
                            "and update the S3 bucket policy to allow access only from the "
                            "CloudFront distribution's OAC. OAC replaces the older Origin Access "
                            "Identity (OAI) mechanism and supports additional features like "
                            "server-side encryption with KMS."
                        ),
                        (
                            "Lambda@Edge and CloudFront Functions",
                            "Lambda@Edge runs Lambda functions at CloudFront edge locations in "
                            "response to four events: viewer request, viewer response, origin "
                            "request, and origin response. Use cases include URL rewriting, "
                            "authentication, A/B testing, and dynamic content generation. "
                            "CloudFront Functions are lighter-weight, running at the edge for "
                            "viewer request and viewer response events with sub-millisecond "
                            "execution time. They are ideal for simple transformations like "
                            "header manipulation, URL redirects, and cache key normalization."
                        ),
                    ],
                    "best_practices": [
                        "Use Origin Access Control to restrict S3 bucket access to CloudFront only, preventing direct S3 access.",
                        "Configure appropriate TTLs based on how frequently content changes — longer for static assets, shorter for dynamic content.",
                        "Use CloudFront Functions for simple, high-volume request/response manipulations; use Lambda@Edge for complex logic.",
                        "Enable AWS WAF on CloudFront distributions to protect against common web exploits and bot traffic.",
                    ],
                    "interview_questions": [
                        "How does CloudFront improve performance? Explain the request flow for a cache hit vs cache miss.",
                        "What is Origin Access Control and why is it important for S3 origins?",
                        "Compare Lambda@Edge and CloudFront Functions. When would you use each?",
                        "How would you set up CloudFront for a single-page application hosted on S3 with an API backend on ALB?",
                    ],
                    "related": [
                        ("S3", "../storage/s3.md"),
                        ("Route 53", "../networking/route53.md"),
                        ("Regions & Availability Zones", "../core_concepts/regions_and_azs.md"),
                    ],
                },
            ],
        },
        "databases": {
            "title": "Databases",
            "topics": [
                {
                    "filename": "rds.md",
                    "title": "RDS (Relational Database Service)",
                    "overview": (
                        "Amazon RDS is a managed relational database service that simplifies the "
                        "setup, operation, and scaling of relational databases in the cloud. RDS "
                        "handles time-consuming administration tasks like hardware provisioning, "
                        "database setup, patching, and backups, allowing you to focus on your "
                        "application. RDS supports multiple database engines: Amazon Aurora "
                        "(MySQL and PostgreSQL compatible), MySQL, PostgreSQL, MariaDB, Oracle, "
                        "and Microsoft SQL Server.\n\n"
                        "A DB instance is the fundamental building block of RDS — it is an isolated "
                        "database environment running in the cloud. You choose the DB instance "
                        "class (CPU, memory), allocated storage (EBS-backed, with options for gp3, "
                        "io1/io2, or magnetic), and the database engine and version. RDS handles "
                        "automated backups (point-in-time recovery within a retention window up to "
                        "35 days) and manual snapshots (which persist until you delete them).\n\n"
                        "For high availability, RDS Multi-AZ deployments maintain a synchronous "
                        "standby replica in a different Availability Zone. If the primary instance "
                        "fails, RDS automatically fails over to the standby, typically within "
                        "60-120 seconds. Read replicas provide read scaling by creating "
                        "asynchronous copies of the database — read traffic can be directed to "
                        "replicas to offload the primary. Read replicas can be in the same Region, "
                        "a different Region (for disaster recovery or serving users in other "
                        "regions), or promoted to standalone databases. Amazon Aurora takes these "
                        "concepts further with a distributed, fault-tolerant storage layer and up "
                        "to 15 read replicas with sub-10ms replica lag."
                    ),
                    "key_concepts": [
                        (
                            "DB Instances",
                            "A DB instance is a database environment in the cloud with compute and "
                            "storage. Instance classes determine the compute and memory capacity "
                            "(e.g., db.m6g.xlarge). Storage uses EBS volumes and can be configured "
                            "with gp3 (general purpose SSD), io1/io2 (provisioned IOPS), or "
                            "magnetic (legacy). Storage Auto Scaling automatically increases storage "
                            "when the free storage falls below a threshold. You can modify instance "
                            "class and storage with minimal downtime using Multi-AZ."
                        ),
                        (
                            "Multi-AZ Deployments",
                            "Multi-AZ creates a synchronous standby replica in a different AZ. "
                            "The primary handles all reads and writes; the standby receives real-"
                            "time replication via synchronous storage-level replication. Failover "
                            "is automatic — RDS updates the DNS record to point to the standby, "
                            "which becomes the new primary. Failover triggers include AZ outage, "
                            "primary instance failure, instance type change, and manual reboot "
                            "with failover. Multi-AZ is for availability, not read scaling."
                        ),
                        (
                            "Read Replicas",
                            "Read replicas use asynchronous replication to create copies of the "
                            "database that serve read traffic. You can create up to 5 read replicas "
                            "for MySQL, MariaDB, PostgreSQL, and Oracle (15 for Aurora). Replicas "
                            "can be within the same AZ, cross-AZ, or cross-Region. Applications "
                            "direct read queries to replica endpoints to offload the primary. "
                            "Replica lag is the delay between a write on the primary and its "
                            "availability on the replica. Replicas can be promoted to standalone "
                            "databases for disaster recovery."
                        ),
                        (
                            "Amazon Aurora",
                            "Aurora is a MySQL and PostgreSQL-compatible database built for the "
                            "cloud. Its storage layer automatically replicates data 6 ways across "
                            "3 AZs, providing 99.99% availability. Aurora supports up to 15 read "
                            "replicas with sub-10ms replica lag (compared to seconds for standard "
                            "RDS replicas). Aurora Serverless v2 automatically scales compute "
                            "capacity based on demand. Aurora Global Database provides cross-region "
                            "replication with sub-second replication lag for disaster recovery "
                            "and low-latency global reads."
                        ),
                        (
                            "Automated Backups",
                            "RDS automated backups perform daily snapshots and capture transaction "
                            "logs, enabling point-in-time recovery (PITR) to any second within "
                            "the retention period (1-35 days, default 7). Backups are stored in "
                            "S3. PITR creates a new DB instance restored to the specified point in "
                            "time. Manual snapshots are user-initiated and persist until explicitly "
                            "deleted, even after the DB instance is deleted. Snapshots can be "
                            "copied across Regions and shared with other accounts."
                        ),
                    ],
                    "best_practices": [
                        "Enable Multi-AZ for all production databases to ensure automatic failover and high availability.",
                        "Use read replicas to offload read traffic from the primary and improve application read performance.",
                        "Set the backup retention period to at least 7 days and test point-in-time recovery procedures regularly.",
                        "Use Aurora for new MySQL/PostgreSQL workloads where you need high availability and performance at scale.",
                    ],
                    "interview_questions": [
                        "Explain the difference between Multi-AZ and Read Replicas. When would you use each?",
                        "How does RDS automated backup and point-in-time recovery work?",
                        "What makes Aurora different from standard RDS MySQL or PostgreSQL? What are the advantages?",
                        "Describe how you would design a highly available database tier using RDS.",
                    ],
                    "related": [
                        ("DynamoDB", "../databases/dynamodb.md"),
                        ("ElastiCache", "../databases/elasticache.md"),
                        ("VPC & Networking", "../core_concepts/vpc_networking.md"),
                    ],
                },
                {
                    "filename": "dynamodb.md",
                    "title": "DynamoDB",
                    "overview": (
                        "Amazon DynamoDB is a fully managed NoSQL database service that delivers "
                        "single-digit millisecond performance at any scale. DynamoDB is a key-value "
                        "and document database that handles more than 10 trillion requests per day "
                        "and supports peaks of more than 20 million requests per second. It is "
                        "serverless — there are no servers to provision, patch, or manage, and it "
                        "automatically scales tables to adjust for capacity while maintaining "
                        "consistent performance.\n\n"
                        "DynamoDB tables store items (rows) identified by a primary key. The "
                        "primary key can be a simple partition key (hash key) or a composite key "
                        "(partition key + sort key). The partition key determines the partition "
                        "where the item is stored, and the sort key enables range queries within "
                        "a partition. Choosing the right partition key is critical for performance "
                        "— it should have high cardinality to distribute data and request load "
                        "evenly across partitions.\n\n"
                        "DynamoDB supports two capacity modes: On-Demand (pay per request, "
                        "no capacity planning needed) and Provisioned (you specify read/write "
                        "capacity units with optional auto-scaling). Global Secondary Indexes "
                        "(GSIs) and Local Secondary Indexes (LSIs) enable efficient querying on "
                        "non-primary-key attributes. DynamoDB Streams captures a time-ordered "
                        "sequence of item-level changes for event-driven architectures. DAX "
                        "(DynamoDB Accelerator) is an in-memory cache that reduces read latency "
                        "from single-digit milliseconds to microseconds."
                    ),
                    "key_concepts": [
                        (
                            "Tables and Primary Keys",
                            "A DynamoDB table is a collection of items. Each item is a collection "
                            "of attributes. The primary key uniquely identifies each item. A "
                            "simple primary key consists of just a partition key (e.g., userId). "
                            "A composite primary key consists of a partition key and sort key "
                            "(e.g., userId + timestamp). The partition key determines which "
                            "partition stores the item (via hashing), while the sort key orders "
                            "items within the partition. Choosing partition keys with high "
                            "cardinality and even request distribution is essential for performance."
                        ),
                        (
                            "Global and Local Secondary Indexes",
                            "GSIs have a different partition key and optional sort key from the "
                            "base table, enabling queries on any attribute. GSIs are eventually "
                            "consistent and have their own provisioned throughput separate from "
                            "the table. LSIs share the same partition key as the table but have a "
                            "different sort key, enabling alternative sort orders within a "
                            "partition. LSIs must be created at table creation time, support "
                            "strongly consistent reads, and share the table's throughput. You can "
                            "have up to 20 GSIs and 5 LSIs per table."
                        ),
                        (
                            "Capacity Modes",
                            "On-Demand mode handles up to double the previous peak traffic "
                            "automatically and charges per read/write request. It is ideal for "
                            "unpredictable workloads, new tables, and spiky traffic. Provisioned "
                            "mode requires you to specify Read Capacity Units (RCUs) and Write "
                            "Capacity Units (WCUs). One RCU provides one strongly consistent read "
                            "or two eventually consistent reads per second for items up to 4 KB. "
                            "One WCU provides one write per second for items up to 1 KB. Auto-"
                            "scaling adjusts provisioned capacity based on utilization targets."
                        ),
                        (
                            "DynamoDB Streams",
                            "Streams capture a time-ordered sequence of item-level modifications "
                            "(insert, update, delete) in a DynamoDB table. Each stream record "
                            "contains the table name, timestamp, and the item data (new image, "
                            "old image, or both). Streams enable event-driven architectures: a "
                            "Lambda function can process stream records to replicate data, update "
                            "search indexes, send notifications, or aggregate analytics. Stream "
                            "records are retained for 24 hours."
                        ),
                        (
                            "DAX (DynamoDB Accelerator)",
                            "DAX is a fully managed, in-memory cache for DynamoDB that delivers "
                            "up to 10x performance improvement — from single-digit milliseconds to "
                            "microseconds — for read-heavy workloads. DAX is API-compatible with "
                            "DynamoDB, so you only need to change the client endpoint. DAX handles "
                            "both item cache (individual GetItem/PutItem results) and query cache "
                            "(Query/Scan results). It runs in your VPC and supports encryption "
                            "at rest and in transit."
                        ),
                    ],
                    "best_practices": [
                        "Design partition keys for uniform distribution — avoid hot partitions by using high-cardinality keys.",
                        "Use On-Demand mode for new tables and unpredictable workloads; switch to Provisioned with auto-scaling once patterns stabilize.",
                        "Project only the attributes you need in GSIs to minimize storage and throughput costs.",
                        "Enable point-in-time recovery (PITR) for continuous backups and protection against accidental deletes.",
                        "Use single-table design patterns to minimize the number of tables and leverage composite keys and GSIs for multiple access patterns.",
                    ],
                    "interview_questions": [
                        "Explain DynamoDB partition keys. Why is partition key design so important for performance?",
                        "What is the difference between GSI and LSI? When would you use each?",
                        "Compare DynamoDB On-Demand vs Provisioned capacity mode. How do you choose?",
                        "How do DynamoDB Streams work? Give an example of an event-driven architecture using Streams.",
                        "What is DAX and when would you use it? What are its limitations?",
                    ],
                    "related": [
                        ("RDS", "../databases/rds.md"),
                        ("ElastiCache", "../databases/elasticache.md"),
                        ("Lambda", "../compute/lambda.md"),
                    ],
                },
                {
                    "filename": "elasticache.md",
                    "title": "ElastiCache",
                    "overview": (
                        "Amazon ElastiCache is a fully managed in-memory data store and cache "
                        "service compatible with Redis and Memcached. It provides sub-millisecond "
                        "latency for caching use cases, reducing load on databases and improving "
                        "application performance. ElastiCache handles node provisioning, software "
                        "patching, failure detection, and recovery, allowing you to focus on "
                        "building your application.\n\n"
                        "ElastiCache supports two engines: Redis and Memcached. Redis is the more "
                        "feature-rich option, supporting complex data structures (strings, hashes, "
                        "lists, sets, sorted sets, bitmaps, streams), persistence (snapshots and "
                        "AOF), replication (primary with up to 5 read replicas), automatic failover "
                        "with Multi-AZ, pub/sub messaging, Lua scripting, and transactions. "
                        "Memcached is simpler, supporting only string key-value pairs, and is "
                        "designed for pure caching with multi-threaded performance and horizontal "
                        "scaling through sharding.\n\n"
                        "Common caching strategies include lazy loading (cache-aside), where the "
                        "application reads from cache first and loads from the database on a miss; "
                        "write-through, where data is written to both the cache and database "
                        "simultaneously; and write-behind (write-back), where data is written to "
                        "cache immediately and flushed to the database asynchronously. ElastiCache "
                        "for Redis supports cluster mode, which partitions data across multiple "
                        "shards for horizontal scaling, and Global Datastore for cross-region "
                        "replication."
                    ),
                    "key_concepts": [
                        (
                            "Redis vs Memcached",
                            "Redis supports rich data structures (strings, hashes, lists, sets, "
                            "sorted sets, HyperLogLogs, streams), persistence, replication, "
                            "automatic failover, pub/sub, Lua scripting, and transactions. It is "
                            "suitable for caching, session management, leaderboards, real-time "
                            "analytics, and message queues. Memcached is a simpler, multi-threaded "
                            "cache that supports only string key-value pairs with no persistence "
                            "or replication. Choose Memcached for simple caching of database queries "
                            "or web pages where you need maximum memory efficiency and horizontal "
                            "scaling."
                        ),
                        (
                            "Caching Strategies: Lazy Loading",
                            "Lazy loading (also called cache-aside or read-through) loads data into "
                            "the cache only when it is requested. On a cache hit, the application "
                            "returns the cached data. On a cache miss, the application reads from "
                            "the database, writes the result to the cache, and returns it. Pros: "
                            "only requested data is cached (no wasted space), cache failures are "
                            "not fatal (just slower). Cons: cache miss penalty (extra round trip), "
                            "stale data if the database changes without invalidating the cache."
                        ),
                        (
                            "Caching Strategies: Write-Through",
                            "Write-through writes data to the cache and the database simultaneously "
                            "whenever data is written. This ensures the cache is always up to date "
                            "with the database. Pros: cache data is never stale, read performance "
                            "is always fast (no misses for recently written data). Cons: write "
                            "penalty (every write operation is slower because it writes to both "
                            "cache and database), cache may contain data that is never read "
                            "(wasting cache memory). Write-through is often combined with lazy "
                            "loading and TTL-based expiration."
                        ),
                        (
                            "Cluster Mode",
                            "ElastiCache for Redis cluster mode partitions data across up to 500 "
                            "shards, each with a primary and up to 5 replicas. Data is distributed "
                            "using hash slots (16,384 slots divided among shards). Cluster mode "
                            "enables horizontal scaling beyond the memory capacity of a single "
                            "node and distributes write load across multiple primaries. Online "
                            "resharding allows adding or removing shards without downtime. "
                            "Non-cluster mode (replication group) has a single shard with a primary "
                            "and replicas — it is simpler but limited to the memory of one node."
                        ),
                    ],
                    "best_practices": [
                        "Use Redis for most use cases due to its richer feature set; use Memcached only for simple string caching at maximum throughput.",
                        "Combine lazy loading with TTL-based expiration to keep cache data reasonably fresh without write-through overhead.",
                        "Enable Multi-AZ with automatic failover for Redis to ensure cache availability during node or AZ failures.",
                        "Monitor cache hit rate and eviction metrics — a low hit rate means the cache is not effective, and high evictions indicate the cache is too small.",
                    ],
                    "interview_questions": [
                        "Compare Redis and Memcached. When would you choose one over the other?",
                        "Explain the lazy loading and write-through caching strategies. What are the pros and cons of each?",
                        "How would you handle cache invalidation in a distributed system using ElastiCache?",
                        "What is ElastiCache for Redis cluster mode? How does data partitioning work across shards?",
                    ],
                    "related": [
                        ("DynamoDB", "../databases/dynamodb.md"),
                        ("RDS", "../databases/rds.md"),
                        ("EC2", "../compute/ec2.md"),
                    ],
                },
            ],
        },
    },
}
