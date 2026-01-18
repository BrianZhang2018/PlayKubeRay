# Module 04: Services - Exercises

## Exercise 1: ClusterIP Service
```bash
kubectl apply -f 03-deployments/basic-deployment.yaml
kubectl apply -f 04-services/clusterip-service.yaml
kubectl get svc
kubectl describe svc nginx-clusterip
```

## Exercise 2: NodePort Service
```bash
kubectl apply -f 03-deployments/deployment-with-replicas.yaml
kubectl apply -f 04-services/nodeport-service.yaml
minikube service nginx-nodeport
```

## Exercise 3: Cleanup
```bash
kubectl delete svc nginx-clusterip nginx-nodeport
kubectl delete deployment nginx-deployment nginx-deployment-replicas
```

---

[← Back to Services](README.md) | [Main Index](../README.md)
