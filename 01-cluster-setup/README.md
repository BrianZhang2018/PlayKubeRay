# Module 01: Cluster Setup

In this module, you'll start your first Kubernetes cluster using Minikube and learn essential kubectl commands.

## What is Minikube?

Minikube is a tool that creates a local Kubernetes cluster for learning and development. It:
- Runs a single-node Kubernetes cluster
- Uses your local machine's resources
- Supports multiple container runtimes (we'll use Docker)
- Provides a Kubernetes dashboard for visual cluster management

Think of Minikube as your personal Kubernetes playground!

## Starting Your First Cluster

### Step 1: Ensure Docker is Running

Before starting Minikube, make sure Docker Desktop is running:
```bash
docker ps
```

If this fails, launch Docker Desktop and wait for it to start.

### Step 2: Start Minikube

Start your Kubernetes cluster:
```bash
minikube start
```

This command will:
1. Pull the Kubernetes Docker image
2. Create a Kubernetes cluster
3. Configure kubectl to use this cluster
4. Take 2-5 minutes on first run (faster on subsequent starts)

**Expected output**:
```
😄  minikube v1.29.0 on Darwin 24.6.0 (arm64)
✨  Using the docker driver based on existing profile
👍  Starting control plane node minikube in cluster minikube
🚜  Pulling base image ...
🔥  Creating docker container (CPUs=2, Memory=4000MB) ...
🐳  Preparing Kubernetes v1.26.0 on Docker 20.10.11 ...
🔎  Verifying Kubernetes components...
🌟  Enabled addons: storage-provisioner, default-storageclass
🏄  Done! kubectl is now configured to use "minikube" cluster and "default" namespace by default
```

### Step 3: Verify Cluster Status

Check that your cluster is running:
```bash
minikube status
```

**Expected output**:
```
minikube
type: Control Plane
host: Running
kubelet: Running
apiserver: Running
kubeconfig: Configured
```

All components should show "Running"!

### Step 4: Verify kubectl is Connected

Check cluster information:
```bash
kubectl cluster-info
```

**Expected output**:
```
Kubernetes control plane is running at https://127.0.0.1:xxxxx
CoreDNS is running at https://127.0.0.1:xxxxx/api/v1/namespaces/kube-system/services/kube-dns:dns/proxy
```

List cluster nodes:
```bash
kubectl get nodes
```

**Expected output**:
```
NAME       STATUS   ROLES           AGE   VERSION
minikube   Ready    control-plane   1m    v1.26.0
```

You should see one node (minikube) with STATUS "Ready".

## Understanding What Just Happened

When you ran `minikube start`, several things happened:

1. **Container Created**: Minikube created a Docker container running Kubernetes components
2. **Kubernetes Installed**: Inside that container, Kubernetes control plane components were started:
   - **API Server**: The central control point for Kubernetes
   - **Scheduler**: Decides where to run pods
   - **Controller Manager**: Maintains cluster state
   - **etcd**: Stores all cluster data
3. **kubectl Configured**: Your kubectl tool was automatically configured to talk to this cluster

## Kubernetes Dashboard

Minikube includes a web-based dashboard for visualizing your cluster:

```bash
minikube dashboard
```

This will:
- Start the dashboard service
- Open your web browser automatically
- Show a visual interface for your cluster

The dashboard is helpful for:
- Viewing running pods
- Checking resource usage
- Debugging issues visually
- Understanding cluster state

**Note**: Leave the terminal window open while using the dashboard. Press `Ctrl+C` to close it when done.

## Essential Minikube Commands

### Cluster Management
```bash
# Start the cluster
minikube start

# Stop the cluster (preserves state)
minikube stop

# Delete the cluster (removes everything)
minikube delete

# Check cluster status
minikube status

# SSH into the Minikube VM/container
minikube ssh

# View Minikube IP address
minikube ip
```

### Addons
Minikube supports addons for extra functionality:
```bash
# List available addons
minikube addons list

# Enable an addon (e.g., metrics-server for resource monitoring)
minikube addons enable metrics-server

# Disable an addon
minikube addons disable metrics-server
```

### Resource Management
```bash
# Pause Kubernetes (saves resources)
minikube pause

# Unpause Kubernetes
minikube unpause

# View cluster resource usage
minikube dashboard
```

## Understanding kubectl

kubectl (Kubernetes Control) is your primary tool for interacting with any Kubernetes cluster. Think of it as the "CLI remote control" for Kubernetes.

### Basic kubectl Syntax

```bash
kubectl [command] [TYPE] [NAME] [flags]
```

- **command**: What to do (get, describe, create, delete, etc.)
- **TYPE**: Resource type (pod, deployment, service, etc.)
- **NAME**: Resource name (optional, omit to see all)
- **flags**: Additional options (--namespace, --output, etc.)

### Examples
```bash
# Get all pods
kubectl get pods

# Get all pods in all namespaces
kubectl get pods --all-namespaces

# Describe a specific pod
kubectl describe pod my-pod

# Get pods with more details
kubectl get pods -o wide
```

For a comprehensive kubectl command reference, see [commands.md](commands.md).

## Cluster Architecture Overview

Your Minikube cluster has several key components:

### Control Plane (Master) Components
These manage the cluster:
- **kube-apiserver**: Front-end for Kubernetes, handles API requests
- **etcd**: Key-value store for all cluster data
- **kube-scheduler**: Assigns pods to nodes
- **kube-controller-manager**: Runs controller processes

### Node Components
These run on worker nodes (in Minikube, the same machine):
- **kubelet**: Agent that runs on each node, manages pods
- **kube-proxy**: Network proxy, handles networking rules
- **Container Runtime**: Docker (in our case) that runs containers

### Addons
Additional cluster features:
- **CoreDNS**: DNS server for service discovery
- **Dashboard**: Web UI for cluster management
- **Metrics Server**: Resource metrics collection

You can see these system components:
```bash
kubectl get pods -n kube-system
```

## Common Issues and Solutions

### Minikube won't start
```bash
# Try deleting and recreating
minikube delete
minikube start
```

### Docker driver issues
```bash
# Ensure Docker Desktop is running
docker ps

# If needed, specify driver explicitly
minikube start --driver=docker
```

### Resource issues
```bash
# Start with more resources
minikube start --cpus=4 --memory=8192
```

### Already running but kubectl can't connect
```bash
# Update kubectl configuration
minikube update-context
```

## Exercise: Explore Your Cluster

Try these commands to familiarize yourself with your new cluster:

1. Check cluster info:
   ```bash
   kubectl cluster-info
   ```

2. List all nodes:
   ```bash
   kubectl get nodes
   ```

3. View system pods:
   ```bash
   kubectl get pods -n kube-system
   ```

4. Get detailed node information:
   ```bash
   kubectl describe node minikube
   ```

5. Check available API resources:
   ```bash
   kubectl api-resources
   ```

6. Open the dashboard:
   ```bash
   minikube dashboard
   ```

## Stopping and Restarting

When you're done for the day:
```bash
# Stop the cluster (keeps your work)
minikube stop
```

When you want to continue learning:
```bash
# Start it again
minikube start
```

The cluster will remember all your resources from previous sessions!

## Next Steps

Now that your cluster is running, proceed to [Module 02: Pods](../02-pods/) to learn about the fundamental building block of Kubernetes applications!

---

[← Back to Prerequisites](../00-prerequisites/) | [Main Index](../README.md) | [Next: Pods →](../02-pods/)
