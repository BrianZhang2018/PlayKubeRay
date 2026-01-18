# Module 03: Deployments - Hands-On Exercises

Complete these exercises to master Kubernetes Deployments.

## Exercise 1: Create Your First Deployment

```bash
kubectl apply -f 03-deployments/basic-deployment.yaml
kubectl get deployments
kubectl get pods
kubectl describe deployment nginx-deployment
```

## Exercise 2: Scale the Deployment

```bash
kubectl scale deployment nginx-deployment --replicas=3
kubectl get pods --watch
```

## Exercise 3: Test Self-Healing

```bash
kubectl get pods
kubectl delete pod <pick-one-pod-name>
kubectl get pods --watch
```

## Exercise 4: Rolling Update

```bash
kubectl set image deployment/nginx-deployment nginx=nginx:1.22
kubectl rollout status deployment/nginx-deployment
kubectl rollout history deployment/nginx-deployment
```

## Exercise 5: Rollback

```bash
kubectl rollout undo deployment/nginx-deployment
kubectl get pods
```

## Exercise 6: Cleanup

```bash
kubectl delete deployment nginx-deployment
kubectl get all
```

---

[← Back to Deployments](README.md) | [Main Index](../README.md)
