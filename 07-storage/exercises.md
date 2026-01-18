# Module 07: Storage - Exercises

## Exercise 1: Shared Volume
```bash
kubectl apply -f 07-storage/volume-example.yaml
kubectl logs volume-test-pod -c writer
kubectl logs volume-test-pod -c reader
kubectl delete pod volume-test-pod
```

## Exercise 2: Persistent Volume
```bash
kubectl apply -f 07-storage/persistent-volume.yaml
kubectl apply -f 07-storage/persistent-volume-claim.yaml
kubectl get pv
kubectl get pvc
kubectl describe pod pvc-pod
```

## Exercise 3: Cleanup
```bash
kubectl delete pod pvc-pod
kubectl delete pvc my-pvc
kubectl delete pv my-pv
```

---

[← Back to Storage](README.md) | [Main Index](../README.md)
