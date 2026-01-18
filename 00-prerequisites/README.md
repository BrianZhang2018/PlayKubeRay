# Module 00: Prerequisites

Before diving into Kubernetes, let's ensure your system has everything needed for a smooth learning experience.

## What You'll Need

### 1. Docker Desktop

**Status**: Already installed (v20.10.11)

Docker Desktop provides the container runtime that Minikube will use to run Kubernetes.

**Important**: Make sure Docker Desktop is running:
- Look for the Docker icon in your menu bar (top-right on macOS)
- If you don't see it, launch Docker Desktop from Applications
- Wait until the icon shows "Docker Desktop is running"

**To verify Docker is working**:
```bash
docker ps
```

If this command runs without errors, Docker is ready!

### 2. kubectl (Kubernetes CLI)

**Status**: Already installed (v1.26.3)

kubectl is the command-line tool for interacting with Kubernetes clusters. You'll use this constantly!

**Already verified during setup check**

### 3. Minikube

**Status**: Already installed (v1.29.0)

Minikube runs a local Kubernetes cluster on your machine. Perfect for learning and development.

**Already verified during setup check**

## System Requirements

### Minimum Requirements
- **CPU**: 2 cores
- **RAM**: 4GB free (2GB minimum, but 4GB recommended)
- **Disk**: 20GB free space
- **Internet**: Required for downloading container images

### Your System
- **Platform**: macOS (Darwin 24.6.0)
- **Architecture**: ARM64 (Apple Silicon)

Your system is well-suited for running Kubernetes locally!

## What is Minikube?

Minikube is a tool that creates a single-node Kubernetes cluster on your local machine. It's:
- Perfect for learning Kubernetes
- Ideal for local development and testing
- Much lighter than a full production cluster
- Runs inside a VM or container (we'll use Docker as the driver)

## What is kubectl?

kubectl (pronounced "kube-control" or "kube-C-T-L") is your primary tool for:
- Deploying applications
- Inspecting cluster resources
- Viewing logs
- Managing cluster operations

Think of it as the "remote control" for your Kubernetes cluster.

## Verification Checklist

Before proceeding to Module 01, verify:

- [ ] Docker Desktop is installed and running
- [ ] You can run `docker ps` without errors
- [ ] kubectl is installed (v1.26.3 confirmed)
- [ ] Minikube is installed (v1.29.0 confirmed)
- [ ] You have at least 4GB RAM available
- [ ] You have at least 20GB disk space free

**Check disk space**:
```bash
df -h ~
```

**Check available RAM**:
```bash
sysctl hw.memsize | awk '{print $2/1024/1024/1024 " GB"}'
```

## Troubleshooting

### Docker daemon not running
If you see "Cannot connect to the Docker daemon":
1. Open Docker Desktop application
2. Wait for it to fully start (whale icon in menu bar)
3. Try `docker ps` again

### kubectl command not found
If kubectl isn't found (unlikely since we verified it):
```bash
brew install kubectl
```

### Minikube command not found
If minikube isn't found (unlikely since we verified it):
```bash
brew install minikube
```

## Next Steps

Once all checks pass, proceed to [Module 01: Cluster Setup](../01-cluster-setup/) where you'll start your first Kubernetes cluster!

## Additional Resources

- [Docker Desktop Documentation](https://docs.docker.com/desktop/)
- [kubectl Documentation](https://kubernetes.io/docs/reference/kubectl/)
- [Minikube Documentation](https://minikube.sigs.k8s.io/docs/)

---

[Back to Main](../README.md) | [Next: Cluster Setup →](../01-cluster-setup/)
