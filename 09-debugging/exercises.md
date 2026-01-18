# Module 09: Debugging - Exercises

## Exercise 1: Debug ImagePullBackOff
```bash
kubectl apply -f 09-debugging/broken-pod.yaml
kubectl get pods
kubectl describe pod broken-image-pod
# Fix: Edit broken-pod.yaml to use valid image, then reapply
```

## Exercise 2: Debug CrashLoopBackOff
```bash
kubectl get pods
kubectl describe pod crashloop-pod
kubectl logs crashloop-pod
kubectl logs crashloop-pod --previous
# Fix: Edit command to not exit with error
```

## Exercise 3: Interactive Debugging
```bash
kubectl run debug-pod --image=busybox --command -- sleep 3600
kubectl exec -it debug-pod -- /bin/sh
# Inside: run commands, explore environment
exit
```

## Exercise 4: Cleanup
```bash
kubectl delete pod broken-image-pod crashloop-pod debug-pod
```

---

[← Back to Debugging](README.md) | [Main Index](../README.md)
