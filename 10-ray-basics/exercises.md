# Module 10: Ray Basics - Hands-On Exercises

Let's get Ray running on your Kubernetes cluster!

---

## Exercise 1: Deploy Ray Cluster (5 minutes)

### Step 1: Clean up previous resources

```bash
# Make sure we start fresh
kubectl delete all --all
kubectl get pods
```

Should only show `No resources found`.

### Step 2: Deploy Ray cluster

```bash
kubectl apply -f 10-ray-basics/ray-cluster.yaml
kubectl apply -f 10-ray-basics/ray-service.yaml
```

### Step 3: Watch pods starting

```bash
kubectl get pods --watch
```

Wait until you see:
```
NAME                          READY   STATUS    RESTARTS   AGE
ray-head-xxxxx-yyyyy          1/1     Running   0          30s
ray-worker-xxxxx-aaaaa        1/1     Running   0          30s
ray-worker-xxxxx-bbbbb        1/1     Running   0          30s
```

**3 pods total**: 1 head + 2 workers

Press `Ctrl+C` when all are running.

### Step 4: Verify Ray cluster

```bash
# See all Ray pods
kubectl get pods -l app=ray

# See Ray services
kubectl get svc

# Get more details
kubectl get all -l app=ray
```

You should see:
- 1 Deployment for ray-head
- 1 Deployment for ray-worker
- 3 Pods total (1 head + 2 workers)
- 2 Services (ray-head-service + ray-dashboard)

**Success!** Your Ray cluster is running on Kubernetes!

---

## Exercise 2: Access Ray Dashboard (3 minutes)

The Ray dashboard shows what's happening in your cluster in real-time!

### Step 1: Port forward to dashboard

```bash
kubectl port-forward service/ray-dashboard 8265:8265
```

Keep this terminal running.

### Step 2: Open dashboard in browser

Open your browser to: **http://localhost:8265**

You should see the Ray Dashboard!

### What to look for:
- **Cluster** tab: Shows 3 nodes (1 head + 2 workers)
- **Jobs** tab: Empty for now (we haven't run anything yet)
- **Actors** tab: Shows Ray system actors
- **Metrics** tab: CPU/Memory usage

Leave the dashboard open - we'll watch it update in real-time!

---

## Exercise 3: Run Simple Distributed Task (10 minutes)

Now let's run Python code that uses Ray!

### Step 1: Find Ray head pod name

```bash
kubectl get pods -l component=head
```

Copy the pod name (something like `ray-head-xxxxx-yyyyy`).

**For convenience, set it as a variable:**
```bash
export RAY_HEAD=$(kubectl get pods -l component=head -o jsonpath='{.items[0].metadata.name}')
echo $RAY_HEAD
```

### Step 2: Copy Python script to Ray head pod

```bash
kubectl cp 10-ray-basics/simple-task.py $RAY_HEAD:/tmp/simple-task.py
```

### Step 3: Run the script

```bash
kubectl exec -it $RAY_HEAD -- python /tmp/simple-task.py
```

### What you'll see:

```
Ray cluster has 4.0 CPUs available
==================================================

1. WITHOUT Ray (slow way - one friend at a time):
   Running 4 tasks sequentially...
Sequential-Worker-0 starting to count to 10...
Sequential-Worker-0 finished! Result: 45
Sequential-Worker-1 starting to count to 10...
...
   Time taken: ~4.0 seconds

2. WITH Ray (fast way - all friends work together!):
   Running 4 tasks in parallel...
Parallel-Worker-0 starting to count to 10...
Parallel-Worker-1 starting to count to 10...
Parallel-Worker-2 starting to count to 10...
Parallel-Worker-3 starting to count to 10...
...
   Time taken: ~1.0 seconds

Speed improvement: 4.00x faster!
```

### Look at the Ray Dashboard!

Switch to your browser (localhost:8265):
- Go to **Jobs** tab - you'll see the job that just ran!
- Check **Metrics** tab - see CPU usage spike!

**Notice**: The parallel version was ~4x faster because all tasks ran at the same time!

---

## Exercise 4: Word Count Example (5 minutes)

Let's process multiple documents in parallel!

### Step 1: Copy and run word count script

```bash
kubectl cp 10-ray-basics/word-count.py $RAY_HEAD:/tmp/word-count.py
kubectl exec -it $RAY_HEAD -- python /tmp/word-count.py
```

### What happens:

```
WORD COUNT EXAMPLE: Counting words across multiple documents
==================================================

We have 4 documents to process:
  Doc 1: 'the quick brown fox jumps over the lazy dog'
  ...

Worker processing document 1: 'the quick brown fox jumps over...'
Worker processing document 2: 'the dog was lazy but the fox...'
Worker processing document 3: 'quick brown dogs and lazy...'
Worker processing document 4: 'the fox and the dog are...'

RESULTS
==================================================
Word frequency (sorted by most common):
  'the': 8 times
  'fox': 4 times
  'dog': 4 times
  ...

Total unique words: 15
Total time: ~0.5 seconds

Ray made this fast by processing all documents in parallel!
```

### Key insight:
All 4 documents were processed **at the same time** by different workers!

**Check the Dashboard** - you'll see another job in the Jobs tab!

---

## Exercise 5: Explore Ray Cluster Internally (5 minutes)

Let's peek inside the Ray cluster!

### Step 1: Get shell access to Ray head

```bash
kubectl exec -it $RAY_HEAD -- /bin/bash
```

You're now inside the Ray head container!

### Step 2: Check Ray cluster status

```bash
ray status
```

You'll see:
- Number of nodes (should be 3)
- Resources available (CPUs, memory)
- Autoscaling status

### Step 3: Check cluster resources via Python

```bash
python3 -c "import ray; ray.init(address='auto'); print(ray.cluster_resources())"
```

Shows available CPUs, memory, etc.

### Step 4: List all nodes

```bash
python3 -c "import ray; ray.init(address='auto'); print(ray.nodes())"
```

Shows details about head and worker nodes.

### Step 5: Exit

```bash
exit
```

---

## Exercise 6: Scale Workers (5 minutes)

Want more processing power? Just add more workers!

### Step 1: Check current workers

```bash
kubectl get pods -l component=worker
```

Should see 2 workers.

### Step 2: Scale to 4 workers

```bash
kubectl scale deployment ray-worker --replicas=4
```

### Step 3: Watch new workers start

```bash
kubectl get pods --watch
```

You'll see 2 new worker pods being created!

Press `Ctrl+C` when all 4 are running.

### Step 4: Check dashboard

Refresh your Ray Dashboard (http://localhost:8265):
- **Cluster** tab should now show **5 nodes** (1 head + 4 workers)!

### Step 5: Run task again with more workers

```bash
kubectl exec -it $RAY_HEAD -- python /tmp/simple-task.py
```

With more workers, you have more CPUs available! Check the output:
```
Ray cluster has 6.0 CPUs available
```

(More CPUs because you have more workers!)

### Step 6: Scale back down

```bash
kubectl scale deployment ray-worker --replicas=2
kubectl get pods
```

Ray automatically adjusts!

---

## Exercise 7: Understand Ray Architecture (3 minutes)

Let's see how the components connect:

### Check the services:

```bash
kubectl get svc
kubectl describe svc ray-head-service
```

Notice:
- **Port 6379**: Ray GCS (Global Control Service) - workers connect here
- **Port 8265**: Dashboard
- **Port 10001**: Client connection

### Check how workers connect:

```bash
kubectl logs $(kubectl get pods -l component=worker -o jsonpath='{.items[0].metadata.name}')
```

You'll see logs showing the worker connected to `ray-head-service:6379`!

### Architecture summary:

```
Workers connect to → ray-head-service:6379 → Ray Head Pod
You access dashboard via → port-forward → ray-dashboard service → Ray Head Pod
```

---

## Exercise 8: Cleanup (2 minutes)

When you're done:

```bash
# Stop port-forward (Ctrl+C in that terminal)

# Delete Ray cluster
kubectl delete -f 10-ray-basics/ray-cluster.yaml
kubectl delete -f 10-ray-basics/ray-service.yaml

# Verify everything is gone
kubectl get all
```

Should only see the `kubernetes` service.

---

## What You Learned

✅ **Ray splits work across multiple workers** - parallelization makes things faster!

✅ **Ray Head coordinates, Workers execute** - simple architecture

✅ **Ray Dashboard** - real-time visibility into your cluster

✅ **Easy to scale** - just increase/decrease worker replicas

✅ **Kubernetes-native** - Ray runs as regular pods and services

✅ **4x speedup** - saw it in action with simple tasks

✅ **Ray is great for**:
   - Machine Learning (training models)
   - Data Processing (ETL pipelines)
   - Simulations (running many experiments)
   - Any CPU-intensive parallel work

---

## Exercise 9: Ray Jobs - Production Approach (15 minutes)

So far you've been running Python scripts interactively with `kubectl exec`. Now let's learn the **production way**: submitting jobs via Ray's Job API!

### What Are Ray Jobs?

**Ray Jobs** let you submit applications to your cluster and Ray manages them:
- Each job gets a unique ID
- Jobs run independently
- Logs are stored and retrievable
- Can monitor job status
- Perfect for automation/CI/CD

---

### Step 1: Install Ray CLI (On Your Mac)

The Ray CLI lets you submit jobs from your laptop:

```bash
pip install -U "ray[default]"
```

Verify installation:
```bash
ray --version
```

---

### Step 2: Enable Job Submission in Ray Head

Our current Ray head doesn't have the job server enabled. We need to update it.

First, let's check the current Ray head configuration:

```bash
kubectl logs $(kubectl get pods -l component=head -o jsonpath='{.items[0].metadata.name}') | grep "dashboard"
```

You'll see it's running on port 8265. The job server runs on the same port!

---

### Step 3: Port Forward to Ray Dashboard (Job Server)

The job server runs on the same port as the dashboard (8265):

```bash
kubectl port-forward service/ray-dashboard 8265:8265
```

Keep this running in a separate terminal.

---

### Step 4: Submit Your First Ray Job

Now submit a job from your Mac!

```bash
ray job submit \
  --address http://localhost:8265 \
  --working-dir 10-ray-basics \
  -- python ray-job-example.py
```

**What happens:**
- Ray uploads `ray-job-example.py` to the cluster
- Runs it on the Ray cluster
- Returns a job ID
- You see output in real-time

**Expected output:**
```
Job submission server address: http://localhost:8265
...
Job 'raysubmit_xxxxx' submitted successfully
...
RAY JOB EXAMPLE: Processing data as a submitted job
...
Job completed successfully!
```

---

### Step 5: List All Jobs

See all jobs that have run:

```bash
ray job list --address http://localhost:8265
```

You'll see:
- Job ID
- Status (SUCCEEDED, RUNNING, FAILED)
- Start time
- End time

---

### Step 6: Get Job Details

Get detailed info about a specific job:

```bash
ray job status --address http://localhost:8265 <job-id>
```

Replace `<job-id>` with the ID from the previous command.

---

### Step 7: View Job Logs

Retrieve logs from a completed job:

```bash
ray job logs --address http://localhost:8265 <job-id>
```

**Key difference from interactive mode:**
- Logs are stored on the cluster
- Can retrieve them anytime
- Don't need to be connected when job runs!

---

### Step 8: Submit Multiple Jobs

Let's submit the same job multiple times:

```bash
ray job submit --address http://localhost:8265 --working-dir 10-ray-basics -- python ray-job-example.py
ray job submit --address http://localhost:8265 --working-dir 10-ray-basics -- python ray-job-example.py
ray job submit --address http://localhost:8265 --working-dir 10-ray-basics -- python ray-job-example.py
```

All three jobs run independently!

Check them:
```bash
ray job list --address http://localhost:8265
```

---

### Step 9: Monitor Jobs via Dashboard

Go to the Ray Dashboard in your browser:
**http://localhost:8265**

Click on the **"Jobs"** tab:
- See all submitted jobs
- Check status
- View logs
- See resource usage per job

---

### Step 10: Stop a Running Job

Submit a long-running job:

```bash
ray job submit \
  --address http://localhost:8265 \
  --working-dir 10-ray-basics \
  -- python -c "import time; print('Starting...'); time.sleep(60); print('Done')"
```

Get the job ID, then stop it:

```bash
ray job stop --address http://localhost:8265 <job-id>
```

Verify it stopped:
```bash
ray job status --address http://localhost:8265 <job-id>
```

Status should show: `FAILED` or `STOPPED`

---

### Comparison: Interactive vs Ray Jobs

Let's see the difference side by side:

**Interactive (what we did in Exercises 1-8):**
```bash
kubectl exec -it $RAY_HEAD -- python /tmp/simple-task.py
```

**Ray Jobs (what we just learned):**
```bash
ray job submit --address http://localhost:8265 --working-dir 10-ray-basics -- python simple-task.py
```

| Aspect | Interactive | Ray Jobs |
|--------|------------|----------|
| **How** | kubectl exec | ray job submit |
| **Tracking** | Manual | Automatic (job ID) |
| **Logs** | Lost when done | Stored, retrievable |
| **Multiple jobs** | Can conflict | Isolated |
| **CI/CD** | Hard | Easy |
| **Production** | ❌ No | ✅ Yes |

---

### When to Use Each?

**Use Interactive when:**
- Learning Ray
- Quick experiments
- Debugging
- One-off tasks

**Use Ray Jobs when:**
- Production workloads
- Automated pipelines
- Need job tracking
- Multiple users
- CI/CD integration

---

### Exercise 9 Summary

You learned:
- ✅ Install Ray CLI on your Mac
- ✅ Submit jobs via `ray job submit`
- ✅ List and monitor jobs
- ✅ Retrieve job logs
- ✅ Stop running jobs
- ✅ Use the Jobs dashboard
- ✅ Understand interactive vs jobs approach

**Congratulations! You now know BOTH ways to run Ray applications!**

---

## Challenge Exercises (Optional)

Try these on your own:

### Challenge 1: Write Your Own Ray Task

Create a Python file that:
- Defines a `@ray.remote` function to calculate squares
- Runs it 10 times in parallel
- Compares parallel vs sequential timing

### Challenge 2: Process More Data

Modify `word-count.py` to process 100 documents instead of 4. See how Ray scales!

### Challenge 3: Monitor Resource Usage

Run tasks while watching:
```bash
kubectl top pods
```

See CPU/Memory usage spike!

### Challenge 4: Multi-Step Pipeline

Create a Ray program with two stages:
1. Stage 1: Process data (multiple tasks)
2. Stage 2: Aggregate results (one task)

---

## Next Steps

Now that you know Ray basics, you can explore:

- **Ray Train**: Distributed ML training
- **Ray Serve**: Model serving and inference
- **Ray Data**: Large-scale data processing
- **Ray Tune**: Hyperparameter optimization
- **Ray RLlib**: Reinforcement learning

Ray has entire libraries built on top of the core distributed computing engine!

---

## Summary

You successfully:
- ✅ Deployed a Ray cluster on Kubernetes
- ✅ Ran distributed Python tasks
- ✅ Saw 4x speedup from parallelization
- ✅ Used the Ray Dashboard
- ✅ Scaled workers dynamically
- ✅ Understood Ray architecture

**Ray + Kubernetes = Easy distributed computing!**

---

[← Back to Ray Basics](README.md) | [Main Index](../README.md)
