# Module 05: ConfigMaps & Secrets

Learn how to manage configuration data and sensitive information in Kubernetes.

## ConfigMaps

ConfigMaps store non-sensitive configuration data as key-value pairs.

Use cases:
- Application settings
- Configuration files
- Environment variables
- Command-line arguments

## Secrets

Secrets store sensitive data like passwords, tokens, keys.

Features:
- Base64 encoded (not encrypted!)
- Can be encrypted at rest (cluster configuration)
- Limited to 1MB

## Example Files

- [configmap-example.yaml](configmap-example.yaml)
- [secret-example.yaml](secret-example.yaml)
- [pod-using-config.yaml](pod-using-config.yaml)

## Hands-On

See [exercises.md](exercises.md)

---

[← Back to Services](../04-services/) | [Main Index](../README.md) | [Next: Namespaces →](../06-namespaces/)
