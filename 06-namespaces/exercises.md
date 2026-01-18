# Module 06: Namespaces - Exercises

## Exercise 1: View Namespaces
```bash
kubectl get namespaces
kubectl get ns
```

## Exercise 2: Create Namespaces and Deployment
```bash
kubectl apply -f 06-namespaces/namespace-example.yaml
kubectl get ns
kubectl get pods -n dev
kubectl get all -n dev
```

## Exercise 3: Compare Namespaces
```bash
kubectl get pods
kubectl get pods -n dev
kubectl get pods --all-namespaces
```

## Exercise 4: Cleanup
```bash
kubectl delete namespace dev prod
```

---

[← Back to Namespaces](README.md) | [Main Index](../README.md)
