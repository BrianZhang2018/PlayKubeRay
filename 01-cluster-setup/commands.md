# Essential kubectl Commands Reference

Quick reference for the most commonly used kubectl commands.

## Basic Command Structure

```bash
kubectl [command] [TYPE] [NAME] [flags]
```

## Viewing Resources

### Get Resources
```bash
# List all pods in current namespace
kubectl get pods

# List all pods in all namespaces
kubectl get pods --all-namespaces
# or short form
kubectl get pods -A

# List pods with more details
kubectl get pods -o wide

# List all resources of a specific type
kubectl get deployments
kubectl get services
kubectl get nodes

# List multiple resource types
kubectl get pods,services,deployments

# Watch for changes (updates in real-time)
kubectl get pods --watch
```

### Describe Resources
Get detailed information about a resource:
```bash
# Describe a specific pod
kubectl describe pod <pod-name>

# Describe a node
kubectl describe node minikube

# Describe a deployment
kubectl describe deployment <deployment-name>
```

## Creating Resources

### Imperative (direct commands)
```bash
# Create a pod
kubectl run nginx --image=nginx

# Create a deployment
kubectl create deployment nginx --image=nginx

# Create a service
kubectl expose deployment nginx --port=80 --type=NodePort
```

### Declarative (using YAML files)
```bash
# Create resources from a YAML file
kubectl apply -f pod.yaml

# Create from multiple files
kubectl apply -f deployment.yaml -f service.yaml

# Create from a directory
kubectl apply -f ./manifests/

# Create from a URL
kubectl apply -f https://example.com/manifest.yaml
```

## Deleting Resources

```bash
# Delete a specific pod
kubectl delete pod <pod-name>

# Delete using a YAML file
kubectl delete -f pod.yaml

# Delete all pods with a label
kubectl delete pods -l app=nginx

# Delete all resources in current namespace
kubectl delete all --all

# Force delete a stuck pod
kubectl delete pod <pod-name> --grace-period=0 --force
```

## Editing Resources

```bash
# Edit a resource in your default editor
kubectl edit pod <pod-name>

# Edit a deployment
kubectl edit deployment <deployment-name>
```

## Logs and Debugging

### Viewing Logs
```bash
# Get logs from a pod
kubectl logs <pod-name>

# Get logs from a specific container in a multi-container pod
kubectl logs <pod-name> -c <container-name>

# Follow logs (like tail -f)
kubectl logs -f <pod-name>

# Get logs from previous pod instance (if crashed)
kubectl logs <pod-name> --previous
```

### Executing Commands in Pods
```bash
# Execute a command in a pod
kubectl exec <pod-name> -- <command>

# Example: list files
kubectl exec nginx-pod -- ls /usr/share/nginx/html

# Get an interactive shell
kubectl exec -it <pod-name> -- /bin/bash
# or
kubectl exec -it <pod-name> -- /bin/sh

# Execute in a specific container
kubectl exec -it <pod-name> -c <container-name> -- /bin/bash
```

### Port Forwarding
Access a pod locally:
```bash
# Forward local port 8080 to pod port 80
kubectl port-forward pod/<pod-name> 8080:80

# Forward to a service
kubectl port-forward service/<service-name> 8080:80
```

## Namespaces

```bash
# List all namespaces
kubectl get namespaces
# or
kubectl get ns

# Create a namespace
kubectl create namespace dev

# Set default namespace for current context
kubectl config set-context --current --namespace=dev

# Get resources from a specific namespace
kubectl get pods -n <namespace>
kubectl get pods --namespace=<namespace>

# Delete a namespace (deletes all resources in it!)
kubectl delete namespace dev
```

## Scaling

```bash
# Scale a deployment
kubectl scale deployment <deployment-name> --replicas=5

# Autoscale based on CPU
kubectl autoscale deployment <deployment-name> --min=2 --max=10 --cpu-percent=80
```

## Rollouts (Updates and Rollbacks)

```bash
# Update image in a deployment
kubectl set image deployment/<deployment-name> <container-name>=<new-image>

# View rollout status
kubectl rollout status deployment/<deployment-name>

# View rollout history
kubectl rollout history deployment/<deployment-name>

# Rollback to previous version
kubectl rollout undo deployment/<deployment-name>

# Rollback to specific revision
kubectl rollout undo deployment/<deployment-name> --to-revision=2

# Pause a rollout
kubectl rollout pause deployment/<deployment-name>

# Resume a rollout
kubectl rollout resume deployment/<deployment-name>
```

## Labels and Selectors

```bash
# Show labels
kubectl get pods --show-labels

# Add a label
kubectl label pod <pod-name> environment=production

# Remove a label
kubectl label pod <pod-name> environment-

# Select pods by label
kubectl get pods -l app=nginx
kubectl get pods -l environment=production,tier=frontend
kubectl get pods -l 'environment in (production,staging)'
```

## Context and Configuration

```bash
# View current context
kubectl config current-context

# List all contexts
kubectl config get-contexts

# Switch context
kubectl config use-context <context-name>

# View cluster info
kubectl cluster-info

# View full config
kubectl config view
```

## Resource Usage

```bash
# View node resource usage (requires metrics-server)
kubectl top nodes

# View pod resource usage
kubectl top pods

# View pod resource usage in all namespaces
kubectl top pods -A
```

## Common Output Formats

```bash
# YAML output
kubectl get pod <pod-name> -o yaml

# JSON output
kubectl get pod <pod-name> -o json

# Wide output (more columns)
kubectl get pods -o wide

# Custom columns
kubectl get pods -o custom-columns=NAME:.metadata.name,STATUS:.status.phase

# Just names
kubectl get pods -o name
```

## Useful Shortcuts

```bash
# Short forms for resource types
po  = pods
svc = services
deploy = deployments
rs = replicasets
ns = namespaces
cm = configmaps
pv = persistentvolumes
pvc = persistentvolumeclaims

# Examples
kubectl get po
kubectl get svc
kubectl describe deploy nginx
```

## Help and Documentation

```bash
# Get help for kubectl
kubectl help

# Get help for a specific command
kubectl get --help
kubectl create --help

# Explain a resource type
kubectl explain pod
kubectl explain deployment.spec

# Get supported API resources
kubectl api-resources

# Get supported API versions
kubectl api-versions
```

## Quick Tips

1. Use `-o wide` for more details: `kubectl get pods -o wide`
2. Use `--watch` to monitor changes: `kubectl get pods --watch`
3. Use `-A` to see resources across all namespaces
4. Use `kubectl explain` to understand resource fields
5. Use tab completion (if configured) to speed up typing
6. Use `-h` or `--help` on any command for quick help

## Common Workflows

### Creating and Managing a Pod
```bash
# Create from YAML
kubectl apply -f my-pod.yaml

# Check status
kubectl get pod my-pod

# View details
kubectl describe pod my-pod

# View logs
kubectl logs my-pod

# Execute command
kubectl exec my-pod -- env

# Delete
kubectl delete pod my-pod
```

### Debugging a Failing Pod
```bash
# Check pod status
kubectl get pod <pod-name>

# Get detailed information
kubectl describe pod <pod-name>

# Check logs
kubectl logs <pod-name>

# Check previous logs if crashed
kubectl logs <pod-name> --previous

# Get shell access
kubectl exec -it <pod-name> -- /bin/sh
```

---

[← Back to Cluster Setup](README.md) | [Main Index](../README.md)
