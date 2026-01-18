# Setup Verification Guide

Run these commands to verify your system is ready for Kubernetes learning.

## Docker Verification

### Check Docker version
```bash
docker --version
```

**Expected output**:
```
Docker version 20.10.11, build dea9396
```

### Verify Docker is running
```bash
docker ps
```

**Expected output**:
```
CONTAINER ID   IMAGE     COMMAND   CREATED   STATUS    PORTS     NAMES
```

If you see a table header (even if empty), Docker is running correctly!

**Common error**:
```
Cannot connect to the Docker daemon at unix:///var/run/docker.sock. Is the docker daemon running?
```

**Solution**: Start Docker Desktop application and wait for it to fully launch.

---

## kubectl Verification

### Check kubectl version
```bash
kubectl version --client
```

**Expected output**:
```
Client Version: version.Info{Major:"1", Minor:"26", GitVersion:"v1.26.3", ...}
```

The version number may differ slightly, but as long as it's 1.20+ you're good!

---

## Minikube Verification

### Check Minikube version
```bash
minikube version
```

**Expected output**:
```
minikube version: v1.29.0
commit: ddac20b4b34a9c8c857fc602203b6ba2679794d3
```

---

## System Resources Check

### Check available disk space
```bash
df -h ~
```

Look for the "Avail" column. You should have at least 20GB free.

**Example output**:
```
Filesystem      Size   Used  Avail Capacity  Mounted on
/dev/disk1s1   500Gi  250Gi  240Gi    51%    /System/Volumes/Data
```

In this example, 240GB is available - more than enough!

### Check total RAM
```bash
sysctl hw.memsize | awk '{print $2/1024/1024/1024 " GB"}'
```

**Example output**:
```
16 GB
```

With 16GB total, you have plenty for Minikube (needs 2-4GB).

### Check CPU cores
```bash
sysctl -n hw.ncpu
```

**Expected**: 2 or more cores

---

## Verification Summary

Run this complete verification script:

```bash
echo "=== Docker Check ==="
docker --version && docker ps > /dev/null 2>&1 && echo "Docker: OK" || echo "Docker: FAILED"

echo ""
echo "=== kubectl Check ==="
kubectl version --client --short 2>/dev/null && echo "kubectl: OK" || echo "kubectl: FAILED"

echo ""
echo "=== Minikube Check ==="
minikube version | head -1 && echo "Minikube: OK" || echo "Minikube: FAILED"

echo ""
echo "=== System Resources ==="
echo "Disk Space Available:"
df -h ~ | grep -v Filesystem | awk '{print "  " $4}'
echo "Total RAM:"
sysctl hw.memsize | awk '{print "  " $2/1024/1024/1024 " GB"}'
echo "CPU Cores:"
sysctl -n hw.ncpu | awk '{print "  " $1 " cores"}'

echo ""
echo "=== Verification Complete ==="
```

If all checks show "OK", you're ready to proceed!

---

## Troubleshooting

### Docker Issues
- **Not installed**: Install from https://www.docker.com/products/docker-desktop
- **Not running**: Launch Docker Desktop from Applications
- **Permission denied**: Make sure Docker Desktop is fully started (check menu bar icon)

### kubectl Issues
- **Not found**: Install with `brew install kubectl`
- **Old version**: Update with `brew upgrade kubectl`

### Minikube Issues
- **Not found**: Install with `brew install minikube`
- **Old version**: Update with `brew upgrade minikube`

---

[← Back to Prerequisites](README.md) | [Main Index](../README.md) | [Next: Cluster Setup →](../01-cluster-setup/)
