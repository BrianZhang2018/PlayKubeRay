# Module 02: Pods

Pods are the smallest and simplest unit in the Kubernetes object model. Understanding pods is essential before moving to higher-level concepts.

## What is a Pod?

A Pod is:
- The smallest deployable unit in Kubernetes
- A wrapper around one or more containers
- Containers in a pod share the same network namespace and storage
- Always scheduled together on the same node
- Ephemeral by design (they come and go)

Think of a pod as a "logical host" - just like how multiple processes can run on one machine, multiple containers can run in one pod.

## Why Pods Instead of Containers?

Kubernetes doesn't run containers directly. Instead, it runs pods because:
1. **Co-location**: Some containers need to run together (sidecar pattern)
2. **Shared resources**: Containers in a pod share network and storage
3. **Atomic unit**: All containers in a pod are scheduled together
4. **Simplified management**: One IP address, one lifecycle

## Pod Lifecycle

Pods go through several phases:

1. **Pending**: Pod accepted but containers not yet created
2. **Running**: Pod bound to node, all containers created, at least one running
3. **Succeeded**: All containers terminated successfully
4. **Failed**: All containers terminated, at least one failed
5. **Unknown**: Pod state cannot be determined

## Single-Container Pods

Most pods run a single container - this is the most common use case.

Example: [simple-pod.yaml](simple-pod.yaml)

## Multi-Container Pods

Sometimes you need multiple containers in one pod. Common patterns:

### Sidecar Pattern
A helper container that assists the main container (logging, monitoring, proxies).

### Ambassador Pattern
A proxy container that represents the main container to the outside world.

### Adapter Pattern
A container that transforms the main container's output.

Example: [multi-container-pod.yaml](multi-container-pod.yaml)

## Pod Networking

Every pod gets:
- **Unique IP address** (within the cluster)
- **Shared localhost** (containers can talk via localhost)
- **Shared network namespace** (same network stack)

Containers in a pod can communicate using:
- `localhost` (same pod)
- Pod IP (different pods)
- Service names (through DNS)

## Pod Storage

Containers in a pod can share storage using **Volumes**:
- Volumes are defined at pod level
- Containers mount volumes at specific paths
- Data survives container restarts
- Data is deleted when pod is deleted

We'll explore volumes in detail in Module 07.

## Important Pod Concepts

### Labels
Key-value pairs attached to pods for organization and selection:
```yaml
metadata:
  labels:
    app: nginx
    environment: production
```

### Annotations
Non-identifying metadata (not used for selection):
```yaml
metadata:
  annotations:
    description: "Web server pod"
    maintainer: "devops@example.com"
```

### Resource Requests and Limits
Control CPU and memory allocation:
```yaml
resources:
  requests:
    memory: "64Mi"
    cpu: "250m"
  limits:
    memory: "128Mi"
    cpu: "500m"
```

## YAML Structure

Every Kubernetes resource YAML has four required fields:

```yaml
apiVersion: v1              # API version
kind: Pod                   # Resource type
metadata:                   # Metadata about the resource
  name: my-pod
spec:                       # Desired state specification
  containers:
  - name: nginx
    image: nginx:latest
```

## Common kubectl Commands for Pods

```bash
# Create a pod
kubectl apply -f pod.yaml

# List all pods
kubectl get pods

# Get detailed info
kubectl describe pod <pod-name>

# View logs
kubectl logs <pod-name>

# Execute command in pod
kubectl exec <pod-name> -- <command>

# Get shell access
kubectl exec -it <pod-name> -- /bin/bash

# Delete pod
kubectl delete pod <pod-name>
```

## Pod vs Deployment

**Question**: When should I create a pod directly?

**Answer**: Almost never in production!

- **Pods**: Ephemeral, no self-healing, no scaling, no rolling updates
- **Deployments**: Manage pods, provide replicas, self-healing, rolling updates

Use pods directly only for:
- Learning and testing
- One-off jobs
- Debug containers

In production, always use Deployments, Jobs, or StatefulSets!

## Hands-On Practice

Complete the exercises in [exercises.md](exercises.md) to practice working with pods.

## What's Next?

In [Module 03: Deployments](../03-deployments/), you'll learn how to manage pods at scale with automatic recovery and updates.

---

[← Back to Cluster Setup](../01-cluster-setup/) | [Main Index](../README.md) | [Next: Deployments →](../03-deployments/)
