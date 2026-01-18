# Module 07: Storage

Learn how to persist data in Kubernetes using Volumes, PersistentVolumes, and PersistentVolumeClaims.

## Storage Types

### Ephemeral Volumes
- **emptyDir**: Temporary storage, deleted when pod deleted
- **hostPath**: Mounts directory from node (not portable)

### Persistent Volumes
- **PersistentVolume (PV)**: Cluster storage resource
- **PersistentVolumeClaim (PVC)**: Request for storage
- **StorageClass**: Dynamic provisioning

## Example Files

- [volume-example.yaml](volume-example.yaml)
- [persistent-volume.yaml](persistent-volume.yaml)
- [persistent-volume-claim.yaml](persistent-volume-claim.yaml)

## Hands-On

See [exercises.md](exercises.md)

---

[← Back to Namespaces](../06-namespaces/) | [Main Index](../README.md) | [Next: Scaling & Updates →](../08-scaling-updates/)
