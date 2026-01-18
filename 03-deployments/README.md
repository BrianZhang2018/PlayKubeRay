# Module 03: Deployments

Deployments are the recommended way to manage pods in Kubernetes. They provide declarative updates, scaling, and self-healing capabilities.

## What is a Deployment?

A Deployment is a higher-level controller that manages ReplicaSets and Pods. It provides:

- **Declarative updates**: Describe desired state, Kubernetes makes it happen
- **Scaling**: Easily scale up or down
- **Self-healing**: Automatically replaces failed pods
- **Rolling updates**: Update with zero downtime
- **Rollback**: Revert to previous versions

## Deployment vs Pod

| Pod | Deployment |
|-----|------------|
| Single instance | Manages multiple replicas |
| No self-healing | Automatically replaces failed pods |
| Manual scaling | Easy scaling |
| No rolling updates | Built-in rolling updates |
| Ephemeral | Ensures desired state |

**Rule**: Always use Deployments in production, not bare Pods!

## How Deployments Work

```
Deployment
    ↓ (manages)
ReplicaSet
    ↓ (creates)
Pods (multiple replicas)
```

- **Deployment**: Defines desired state
- **ReplicaSet**: Ensures exact number of pod replicas
- **Pods**: Actual running containers

You work with Deployments, Kubernetes handles ReplicaSets automatically.

## Basic Deployment Structure

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: my-app
spec:
  replicas: 3                 # How many pods
  selector:
    matchLabels:
      app: my-app             # Which pods this deployment manages
  template:                   # Pod template
    metadata:
      labels:
        app: my-app
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```

Key sections:
- **replicas**: Desired number of pod copies
- **selector**: How deployment finds its pods (must match template labels)
- **template**: Pod specification to create

## Scaling

Deployments make scaling trivial:

```bash
# Scale to 5 replicas
kubectl scale deployment my-app --replicas=5

# Or edit the YAML and reapply
# Change replicas: 3 to replicas: 5
kubectl apply -f deployment.yaml
```

Kubernetes will:
- Create new pods if scaling up
- Terminate pods if scaling down
- Maintain desired state automatically

## Rolling Updates

Change the container image without downtime:

```bash
# Update image
kubectl set image deployment/my-app nginx=nginx:1.22

# Or edit YAML and reapply
kubectl apply -f deployment.yaml
```

Kubernetes will:
1. Create new pods with new image
2. Wait for them to be ready
3. Terminate old pods gradually
4. Ensure availability throughout

## Update Strategies

### RollingUpdate (Default)
- Gradually replaces old pods with new ones
- Zero downtime
- Can specify maxSurge and maxUnavailable

### Recreate
- Terminates all old pods
- Creates all new pods
- Causes downtime
- Useful for apps that can't run multiple versions

## Common kubectl Commands for Deployments

```bash
# Create deployment
kubectl apply -f deployment.yaml

# List deployments
kubectl get deployments

# Get detailed info
kubectl describe deployment my-app

# Scale deployment
kubectl scale deployment my-app --replicas=5

# Update image
kubectl set image deployment/my-app nginx=nginx:1.22

# View rollout status
kubectl rollout status deployment/my-app

# View rollout history
kubectl rollout history deployment/my-app

# Rollback to previous version
kubectl rollout undo deployment/my-app

# Delete deployment (deletes pods too!)
kubectl delete deployment my-app
```

## Deployment Status

Check deployment status:

```bash
kubectl get deployment my-app
```

Columns:
- **READY**: How many replicas are ready (e.g., 3/3)
- **UP-TO-DATE**: How many replicas have the latest template
- **AVAILABLE**: How many replicas are available

## Self-Healing in Action

Deployments automatically maintain desired state:

```bash
# Create deployment with 3 replicas
kubectl apply -f deployment.yaml

# Delete a pod
kubectl delete pod <pod-name>

# Watch as deployment creates a replacement
kubectl get pods --watch
```

You'll see a new pod created automatically!

## Examples

See the example files:
- [basic-deployment.yaml](basic-deployment.yaml) - Simple deployment with 1 replica
- [deployment-with-replicas.yaml](deployment-with-replicas.yaml) - Deployment with 3 replicas

## Hands-On Practice

Complete the exercises in [exercises.md](exercises.md) to practice working with deployments.

## What's Next?

In [Module 04: Services](../04-services/), you'll learn how to expose your deployments for networking.

---

[← Back to Pods](../02-pods/) | [Main Index](../README.md) | [Next: Services →](../04-services/)
