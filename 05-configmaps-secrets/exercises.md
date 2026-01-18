# Module 05: ConfigMaps & Secrets - Exercises

## Exercise 1: Create ConfigMap and Secret
```bash
kubectl apply -f 05-configmaps-secrets/configmap-example.yaml
kubectl apply -f 05-configmaps-secrets/secret-example.yaml
kubectl get configmaps
kubectl get secrets
kubectl describe configmap app-config
```

## Exercise 2: Use in Pod
```bash
kubectl apply -f 05-configmaps-secrets/pod-using-config.yaml
kubectl logs config-test-pod
```

## Exercise 3: Decode Secret
```bash
kubectl get secret app-secret -o jsonpath='{.data.password}' | base64 --decode
echo
```

## Exercise 4: Cleanup
```bash
kubectl delete pod config-test-pod
kubectl delete configmap app-config
kubectl delete secret app-secret
```

---

[← Back to ConfigMaps & Secrets](README.md) | [Main Index](../README.md)
