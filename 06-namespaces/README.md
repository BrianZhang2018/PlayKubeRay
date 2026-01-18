# Module 06: Namespaces

Namespaces provide a way to divide cluster resources between multiple users, teams, or projects.

## What are Namespaces?

Namespaces are virtual clusters within a physical cluster. They provide:

- **Resource isolation**: Separate resources by team, project, or environment
- **Access control**: Different permissions per namespace
- **Resource quotas**: Limit resources per namespace
- **Name scoping**: Same resource names in different namespaces

## Default Namespaces

Kubernetes creates these namespaces automatically:

- **default**: Where resources go if you don't specify a namespace
- **kube-system**: For Kubernetes system components
- **kube-public**: Publicly readable, used for cluster information
- **kube-node-lease**: For node heartbeat data

## Example Files

- [namespace-example.yaml](namespace-example.yaml)

## Hands-On

See [exercises.md](exercises.md)

---

[← Back to ConfigMaps & Secrets](../05-configmaps-secrets/) | [Main Index](../README.md) | [Next: Storage →](../07-storage/)
