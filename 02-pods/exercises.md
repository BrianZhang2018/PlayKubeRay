# Module 02: Pods - Hands-On Exercises

Complete these exercises to practice working with pods.

## Exercise 1: Create Your First Pod

### Task
Create and interact with a simple nginx pod.

### Steps

1. **Apply the pod manifest**:
   ```bash
   kubectl apply -f 02-pods/simple-pod.yaml
   ```

2. **Verify the pod is running**:
   ```bash
   kubectl get pods
   ```

   Expected STATUS: `Running`

3. **Get detailed pod information**:
   ```bash
   kubectl describe pod nginx-pod
   ```

   Look for:
   - Pod IP address
   - Node it's running on
   - Events (shows what happened during creation)

4. **View pod logs**:
   ```bash
   kubectl logs nginx-pod
   ```

5. **Get more details with wide output**:
   ```bash
   kubectl get pod nginx-pod -o wide
   ```

### Expected Outcome
- Pod should be in Running state
- You should see pod IP, node placement, and container status

---

## Exercise 2: Execute Commands in a Pod

### Task
Run commands inside the nginx pod.

### Steps

1. **Execute a simple command**:
   ```bash
   kubectl exec nginx-pod -- nginx -v
   ```

   This shows the nginx version.

2. **List files in the web root**:
   ```bash
   kubectl exec nginx-pod -- ls /usr/share/nginx/html
   ```

3. **View the default index page**:
   ```bash
   kubectl exec nginx-pod -- cat /usr/share/nginx/html/index.html
   ```

4. **Get an interactive shell**:
   ```bash
   kubectl exec -it nginx-pod -- /bin/bash
   ```

   Once inside:
   ```bash
   hostname
   env | grep KUBERNETES
   exit
   ```

### Expected Outcome
- You can execute commands inside the container
- The hostname matches the pod name
- You see Kubernetes environment variables

---

## Exercise 3: Access the Pod

### Task
Access the nginx web server running in the pod.

### Steps

1. **Get the pod IP**:
   ```bash
   kubectl get pod nginx-pod -o wide
   ```

   Note the IP address (e.g., 172.17.0.3)

2. **Port forward to access locally**:
   ```bash
   kubectl port-forward nginx-pod 8080:80
   ```

   Keep this terminal open.

3. **In a new terminal, test the connection**:
   ```bash
   curl localhost:8080
   ```

   You should see the nginx welcome page HTML.

4. **Stop port forwarding**:
   Press `Ctrl+C` in the terminal running port-forward.

### Expected Outcome
- You can access the nginx server on localhost:8080
- You see the HTML response

---

## Exercise 4: Modify Pod Content

### Task
Change the default nginx page.

### Steps

1. **Create a custom HTML file in the pod**:
   ```bash
   kubectl exec nginx-pod -- /bin/bash -c 'echo "<h1>Hello from Kubernetes!</h1>" > /usr/share/nginx/html/index.html'
   ```

2. **Port forward again**:
   ```bash
   kubectl port-forward nginx-pod 8080:80
   ```

3. **Test the change**:
   ```bash
   curl localhost:8080
   ```

   You should see your custom message!

4. **Stop port forwarding**: `Ctrl+C`

### Expected Outcome
- The default page is replaced with your custom content
- Changes persist until the container restarts

---

## Exercise 5: View Pod YAML

### Task
Understand the full pod specification.

### Steps

1. **Get the pod as YAML**:
   ```bash
   kubectl get pod nginx-pod -o yaml
   ```

2. **Get just the spec section**:
   ```bash
   kubectl get pod nginx-pod -o yaml | grep -A 20 "^spec:"
   ```

3. **Save pod definition to a file**:
   ```bash
   kubectl get pod nginx-pod -o yaml > my-pod-backup.yaml
   ```

### Expected Outcome
- You see the complete pod definition
- Notice Kubernetes adds many fields automatically (status, metadata, etc.)

---

## Exercise 6: Work with Multi-Container Pods

### Task
Create and explore a pod with multiple containers.

### Steps

1. **Create the multi-container pod**:
   ```bash
   kubectl apply -f 02-pods/multi-container-pod.yaml
   ```

2. **Check pod status**:
   ```bash
   kubectl get pods
   ```

   Look for `READY 2/2` (2 containers running)

3. **View logs from the nginx container**:
   ```bash
   kubectl logs multi-container-pod -c nginx
   ```

4. **View logs from the log-watcher container**:
   ```bash
   kubectl logs multi-container-pod -c log-watcher
   ```

5. **Follow the log-watcher logs in real-time**:
   ```bash
   kubectl logs -f multi-container-pod -c log-watcher
   ```

   Press `Ctrl+C` to stop.

6. **Exec into the nginx container**:
   ```bash
   kubectl exec -it multi-container-pod -c nginx -- /bin/bash
   ```

   Inside:
   ```bash
   ls /var/log/nginx
   exit
   ```

7. **Exec into the log-watcher container**:
   ```bash
   kubectl exec -it multi-container-pod -c log-watcher -- /bin/sh
   ```

   Inside:
   ```bash
   ls /logs
   exit
   ```

### Expected Outcome
- Both containers are running in the same pod
- They share the same storage volume
- You can interact with each container separately

---

## Exercise 7: Watch Pod Behavior

### Task
Observe how Kubernetes manages pods.

### Steps

1. **Open a watch on pods** (in one terminal):
   ```bash
   kubectl get pods --watch
   ```

2. **In another terminal, delete nginx-pod**:
   ```bash
   kubectl delete pod nginx-pod
   ```

3. **Observe in the watch terminal**:
   - Status changes to `Terminating`
   - Pod disappears after a few seconds

4. **Stop the watch**: `Ctrl+C`

### Expected Outcome
- You see the pod termination process in real-time
- Pod is completely removed (no self-healing for bare pods!)

---

## Exercise 8: Labels and Selectors

### Task
Use labels to organize and select pods.

### Steps

1. **View pod labels**:
   ```bash
   kubectl get pods --show-labels
   ```

2. **Filter pods by label**:
   ```bash
   kubectl get pods -l app=multi-container-example
   ```

3. **Add a label to the multi-container pod**:
   ```bash
   kubectl label pod multi-container-pod tier=frontend
   ```

4. **View labels again**:
   ```bash
   kubectl get pods --show-labels
   ```

5. **Remove a label**:
   ```bash
   kubectl label pod multi-container-pod tier-
   ```

### Expected Outcome
- You can filter resources by labels
- Labels can be added and removed dynamically

---

## Exercise 9: Pod Resource Inspection

### Task
Explore pod events and status.

### Steps

1. **Describe the multi-container pod**:
   ```bash
   kubectl describe pod multi-container-pod
   ```

   Look at:
   - **Containers section**: Shows each container
   - **Conditions section**: Shows pod health
   - **Events section**: Shows what happened

2. **Check pod status programmatically**:
   ```bash
   kubectl get pod multi-container-pod -o jsonpath='{.status.phase}'
   echo
   ```

3. **Get pod IP**:
   ```bash
   kubectl get pod multi-container-pod -o jsonpath='{.status.podIP}'
   echo
   ```

### Expected Outcome
- You understand how to extract specific pod information
- You can use `describe` for debugging

---

## Exercise 10: Cleanup

### Task
Remove all pods created in this module.

### Steps

1. **Delete multi-container pod**:
   ```bash
   kubectl delete pod multi-container-pod
   ```

2. **Verify all pods are gone**:
   ```bash
   kubectl get pods
   ```

   Should show: `No resources found in default namespace.`

3. **Or delete using the YAML file**:
   ```bash
   kubectl delete -f 02-pods/multi-container-pod.yaml
   ```

### Expected Outcome
- All pods are deleted
- Namespace is clean

---

## Challenge Exercises

Try these on your own:

### Challenge 1: Create a Pod Imperatively
Create an nginx pod without using YAML:
```bash
kubectl run challenge-pod --image=nginx --port=80 --labels=challenge=true
```

### Challenge 2: Debug a Broken Pod
Create a pod with a non-existent image and practice debugging:
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: broken-pod
spec:
  containers:
  - name: app
    image: nginx:doesnotexist
```

Apply it and use `kubectl describe` and `kubectl logs` to investigate.

### Challenge 3: Create a Pod with Resource Limits
Modify `simple-pod.yaml` to add resource requests and limits, then apply it.

---

## Summary

You should now be able to:
- ✅ Create pods from YAML files
- ✅ View pod status and details
- ✅ Execute commands in containers
- ✅ Access pods via port forwarding
- ✅ Work with multi-container pods
- ✅ View logs from specific containers
- ✅ Use labels to organize pods
- ✅ Delete pods

## Next Steps

Proceed to [Module 03: Deployments](../03-deployments/) to learn how to manage pods at scale!

---

[← Back to Pods](README.md) | [Main Index](../README.md) | [Next: Deployments →](../03-deployments/)
