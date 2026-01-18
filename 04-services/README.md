# Module 04: Services

Services provide stable networking for your pods. Learn how to expose applications within and outside your cluster.

## What is a Service?

A Service is an abstraction that defines a logical set of Pods and a policy to access them. Services provide:

- **Stable IP address**: Doesn't change when pods are replaced
- **DNS name**: Access via service name
- **Load balancing**: Distributes traffic across pods
- **Service discovery**: Automatic DNS registration

## Why Do We Need Services?

Pods are ephemeral:
- They get created and destroyed
- IP addresses change
- No stable network identity

Services solve this by providing a stable endpoint!

## Service Types

### 1. ClusterIP (Default)
- Exposes service on internal cluster IP
- Only accessible within cluster
- Used for internal communication

### 2. NodePort
- Exposes service on each Node's IP at a static port
- Accessible from outside cluster via `<NodeIP>:<NodePort>`
- Port range: 30000-32767

### 3. LoadBalancer
- Creates external load balancer (cloud providers)
- Gets external IP address
- Routes traffic to service

### 4. ExternalName
- Maps service to a DNS name
- Used for external services

## Example Files

- [clusterip-service.yaml](clusterip-service.yaml)
- [nodeport-service.yaml](nodeport-service.yaml)

## Hands-On Practice

See [exercises.md](exercises.md)

---

[← Back to Deployments](../03-deployments/) | [Main Index](../README.md) | [Next: ConfigMaps & Secrets →](../05-configmaps-secrets/)
