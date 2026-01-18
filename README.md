# Kubernetes Learning Project

Welcome to your hands-on Kubernetes learning journey! This project is structured to take you from zero to confident with Kubernetes basics through progressive, practical modules.

## Learning Objectives

By completing this course, you will:
- Understand core Kubernetes architecture and concepts
- Deploy and manage applications on a local Kubernetes cluster
- Work confidently with Pods, Deployments, Services, and other key resources
- Debug common Kubernetes issues
- Use kubectl effectively for cluster management

## Prerequisites

- macOS machine (you're on Darwin/macOS)
- Docker Desktop installed and running
- At least 4GB RAM available for Minikube
- Basic command-line knowledge
- Text editor (VS Code recommended)

## Course Modules

Work through these modules sequentially. Each builds on concepts from previous modules.

### [Module 00: Prerequisites](00-prerequisites/)
Verify your system is ready for Kubernetes learning.
- Check Docker installation
- Verify kubectl and minikube
- System requirements validation

### [Module 01: Cluster Setup](01-cluster-setup/)
Get your first Kubernetes cluster running.
- Start Minikube cluster
- Explore the Kubernetes dashboard
- Learn essential kubectl commands

### [Module 02: Pods](02-pods/)
Learn about the smallest deployable unit in Kubernetes.
- Create single-container pods
- Work with multi-container pods
- View logs and execute commands in pods

### [Module 03: Deployments](03-deployments/)
Manage application replicas and updates.
- Understand Deployments vs Pods
- Create and scale deployments
- Manage replica sets

### [Module 04: Services](04-services/)
Expose your applications for networking.
- ClusterIP, NodePort, and LoadBalancer services
- Service discovery
- Label selectors

### [Module 05: ConfigMaps & Secrets](05-configmaps-secrets/)
Manage application configuration and sensitive data.
- Create and use ConfigMaps
- Work with Secrets securely
- Inject configuration into pods

### [Module 06: Namespaces](06-namespaces/)
Organize and isolate resources.
- Create and manage namespaces
- Resource isolation
- Working across namespaces

### [Module 07: Storage](07-storage/)
Persist data in Kubernetes.
- Volumes and volume types
- PersistentVolumes and PersistentVolumeClaims
- StatefulSets (introduction)

### [Module 08: Scaling & Updates](08-scaling-updates/)
Scale applications and perform rolling updates.
- Manual scaling
- Rolling updates and rollbacks
- Update strategies

### [Module 09: Debugging](09-debugging/)
Troubleshoot common Kubernetes issues.
- Debugging techniques
- Common error scenarios
- kubectl debugging commands

### [Module 10: Ray.io Basics](10-ray-basics/)
Learn distributed computing with Ray on Kubernetes.
- Deploy a Ray cluster
- Run distributed tasks in parallel
- See 4x speed improvements
- Use Ray Dashboard for monitoring
- Scale workers dynamically

## How to Use This Guide

1. **Work sequentially**: Start with Module 00 and progress through each module in order
2. **Hands-on practice**: Each module has exercises - actually run the commands and apply the YAML files
3. **Take your time**: Don't rush. Understanding concepts is more important than speed
4. **Experiment**: Try modifying YAML files and see what happens
5. **Clean up**: After each module, delete resources to keep your cluster clean

## Recommended Learning Pace

- **Fast track**: 1-2 modules per day (complete in 5-9 days)
- **Steady pace**: 1 module every 2 days (complete in 2-3 weeks)
- **Relaxed pace**: 1 module per week (complete in 2-3 months)

Choose the pace that works for your schedule and learning style.

## Getting Help

If you get stuck:
1. Check the module's README for explanations
2. Use `kubectl describe` to see detailed resource information
3. Check pod logs with `kubectl logs`
4. Review Kubernetes official documentation: https://kubernetes.io/docs/

## Ready to Start?

Begin with [Module 00: Prerequisites](00-prerequisites/) to verify your system is ready!

---

**Happy Learning!** Remember: Kubernetes has a learning curve, but hands-on practice makes it much clearer.
