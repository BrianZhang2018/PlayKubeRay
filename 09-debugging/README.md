# Module 09: Debugging

Learn essential debugging techniques for troubleshooting Kubernetes applications.

## Common Debugging Commands

### Check Pod Status
```bash
kubectl get pods
kubectl describe pod <pod-name>
```

### View Logs
```bash
kubectl logs <pod-name>
kubectl logs <pod-name> --previous
kubectl logs -f <pod-name>
```

### Execute Commands
```bash
kubectl exec -it <pod-name> -- /bin/sh
```

### Port Forward
```bash
kubectl port-forward pod/<pod-name> 8080:80
```

## Common Pod States

- **Pending**: Waiting to be scheduled
- **ContainerCreating**: Pulling image, creating container
- **Running**: All good!
- **CrashLoopBackOff**: Container keeps crashing
- **ImagePullBackOff**: Can't pull container image
- **Error**: Container exited with error
- **Completed**: Container finished successfully

## Example Files

- [broken-pod.yaml](broken-pod.yaml)

## Hands-On

See [exercises.md](exercises.md)

---

[← Back to Scaling & Updates](../08-scaling-updates/) | [Main Index](../README.md)
