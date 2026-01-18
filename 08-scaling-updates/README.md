# Module 08: Scaling & Updates

Master scaling applications and performing rolling updates with zero downtime.

## Scaling

### Manual Scaling
```bash
kubectl scale deployment my-app --replicas=5
```

### Autoscaling (HPA)
Horizontal Pod Autoscaler automatically scales based on metrics like CPU usage.

## Rolling Updates

Update applications without downtime:

```bash
kubectl set image deployment/my-app container=new-image:v2
kubectl rollout status deployment/my-app
```

## Rollback

Revert to previous version:

```bash
kubectl rollout undo deployment/my-app
kubectl rollout history deployment/my-app
```

## Example Files

- [scaling-example.yaml](scaling-example.yaml)

## Hands-On

See [exercises.md](exercises.md)

---

[← Back to Storage](../07-storage/) | [Main Index](../README.md) | [Next: Debugging →](../09-debugging/)
