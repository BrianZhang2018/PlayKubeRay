# Module 08: Scaling & Updates - Exercises

## Exercise 1: Scaling
```bash
kubectl apply -f 08-scaling-updates/scaling-example.yaml
kubectl get pods
kubectl scale deployment webapp --replicas=5
kubectl get pods --watch
```

## Exercise 2: Rolling Update
```bash
kubectl set image deployment/webapp nginx=nginx:1.21
kubectl rollout status deployment/webapp
kubectl get pods
```

## Exercise 3: Rollout History
```bash
kubectl rollout history deployment/webapp
```

## Exercise 4: Rollback
```bash
kubectl rollout undo deployment/webapp
kubectl get pods
```

## Exercise 5: Cleanup
```bash
kubectl delete deployment webapp
```

---

[← Back to Scaling & Updates](README.md) | [Main Index](../README.md)
