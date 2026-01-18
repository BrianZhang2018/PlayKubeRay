# Module 10: Ray.io Basics

Welcome to distributed computing! Ray makes it easy to split work across multiple computers (or containers).

## What is Ray? (Simple Explanation)

Imagine you have a **HUGE pile of LEGO bricks** to sort by color.

### Without Ray (One Person)
```
You: *sorting alone*
Time: 1 hour
You: 😴 (bored and tired)
```

### With Ray (Ten Friends)
```
Friend 1: Red bricks
Friend 2: Blue bricks
Friend 3: Green bricks
... (and so on)

Time: 6 minutes!
Everyone: 🎉 (done fast!)
```

**That's Ray!** It splits big jobs across many workers so you finish faster.

---

## Why Use Ray?

Ray is popular for:
- **Machine Learning**: Training models faster
- **Data Processing**: Processing huge datasets
- **Simulations**: Running many experiments at once
- **Any parallel work**: Anything that can be split into smaller tasks

**Real example**: Training an AI model might take 10 hours on one computer, but only 1 hour with Ray across 10 computers!

---

## How Ray Works

```
Ray Cluster
├─ Ray Head (1 pod)
│  └─ The "Boss" - coordinates all work
│
└─ Ray Workers (2+ pods)
   └─ The "Workers" - do the actual tasks
```

### Ray Head Node
- The coordinator/manager
- Keeps track of all workers
- Distributes tasks
- Collects results
- Runs the Ray Dashboard

### Ray Worker Nodes
- Execute the actual tasks
- Report back to head
- Can scale up/down easily

---

## Ray on Kubernetes

When you deploy Ray on Kubernetes:

```
Kubernetes Cluster (your Minikube)
│
├─ Ray Head Pod
│  └─ Container running Ray head process
│
├─ Ray Worker Pod #1
│  └─ Container running Ray worker process
│
└─ Ray Worker Pod #2
   └─ Container running Ray worker process
```

All connected through Kubernetes Services!

---

## Ray Components

### 1. Ray Core
The basic distributed computing engine. You write:

```python
import ray

@ray.remote
def my_task(x):
    return x * 2

# Run task on a worker
result = ray.get(my_task.remote(5))
```

### 2. Ray Dashboard
A web interface showing:
- How many workers you have
- What tasks are running
- CPU/Memory usage
- Job history

### 3. Ray Libraries
Higher-level tools built on Ray:
- **Ray Train**: Distributed ML training
- **Ray Serve**: Model serving
- **Ray Data**: Large-scale data processing
- **Ray Tune**: Hyperparameter tuning

(We'll focus on Ray Core in this module)

---

## What We'll Build

In this module, you'll:

1. **Deploy a Ray Cluster** (1 head + 2 workers)
2. **Access Ray Dashboard** (see your cluster)
3. **Run Simple Tasks** (see parallelization in action)
4. **Process Data** (word counting example)
5. **Scale Workers** (add more workers on the fly)

---

## Architecture Diagram

```
┌─────────────────────────────────────────┐
│         Your Mac (kubectl)              │
└─────────────────┬───────────────────────┘
                  │
    ┌─────────────▼─────────────────┐
    │   Minikube (Kubernetes)       │
    │                               │
    │  ┌─────────────────────────┐ │
    │  │  ray-head-service       │ │
    │  │  (ClusterIP)            │ │
    │  └──────┬──────────────────┘ │
    │         │                     │
    │  ┌──────▼──────────────────┐ │
    │  │  Ray Head Pod           │ │
    │  │  - Coordinates work     │ │
    │  │  - Dashboard (port 8265)│ │
    │  └─────────────────────────┘ │
    │         │                     │
    │  ┌──────▼──────────────────┐ │
    │  │  Ray Worker Pod #1      │ │
    │  │  - Executes tasks       │ │
    │  └─────────────────────────┘ │
    │         │                     │
    │  ┌──────▼──────────────────┐ │
    │  │  Ray Worker Pod #2      │ │
    │  │  - Executes tasks       │ │
    │  └─────────────────────────┘ │
    │                               │
    └───────────────────────────────┘
```

---

## How Ray Parallelizes Work

### Sequential (Normal Python)
```
Task 1 → Task 2 → Task 3 → Task 4
[====][====][====][====]
Total time: 4 seconds
```

### Parallel (With Ray)
```
Task 1 [====]
Task 2 [====]
Task 3 [====]
Task 4 [====]
Total time: 1 second (all at once!)
```

---

## Key Concepts

### @ray.remote Decorator
Marks a function to run on a worker:

```python
@ray.remote
def process_data(data):
    # This runs on a worker, not your main program!
    return result
```

### .remote() Method
Starts a task asynchronously (doesn't wait):

```python
# Starts task, returns immediately
future = process_data.remote(my_data)
```

### ray.get()
Waits for result:

```python
# Wait for task to finish, get result
result = ray.get(future)
```

### Putting It Together
```python
# Start many tasks at once
tasks = [process_data.remote(x) for x in range(10)]

# Wait for all to finish
results = ray.get(tasks)  # List of 10 results
```

---

## When to Use Ray

**Good for:**
- ✅ Many independent tasks (embarrassingly parallel)
- ✅ CPU-intensive computations
- ✅ Processing large datasets
- ✅ Training ML models
- ✅ Running simulations

**Not ideal for:**
- ❌ Small, quick tasks (overhead not worth it)
- ❌ Tasks that depend on each other heavily
- ❌ Tasks that need a lot of communication between workers

---

## Hands-On Time!

Ready to see Ray in action? Head to [exercises.md](exercises.md) to:

1. Deploy your Ray cluster
2. Watch the dashboard
3. Run distributed tasks
4. See the speed difference!

---

## Two Ways to Run Ray Applications

Ray supports two main approaches for running applications:

### 1. Interactive Mode (What We'll Start With)

**How it works:**
- SSH/exec into Ray head pod
- Run Python scripts directly
- See results immediately

**Good for:**
- ✅ Learning and experimenting
- ✅ Debugging
- ✅ Quick tests
- ✅ Development

**Example:**
```bash
kubectl exec -it ray-head-xxxxx -- python script.py
```

---

### 2. Ray Jobs (Production Approach)

**How it works:**
- Submit job via CLI or REST API
- Ray manages job lifecycle
- Jobs run independently
- Can monitor and manage remotely

**Good for:**
- ✅ Production workloads
- ✅ CI/CD pipelines
- ✅ Scheduled/automated jobs
- ✅ Multi-user environments

**Example:**
```bash
ray job submit --address http://ray-head:8265 -- python script.py
```

---

## Ray Jobs vs Interactive: When to Use Each?

| Feature | Interactive | Ray Jobs |
|---------|------------|----------|
| **Setup** | Simple (just exec) | Needs job server enabled |
| **Use case** | Learning, debugging | Production, automation |
| **Job tracking** | Manual | Automatic (job ID, status) |
| **Logs** | Immediate stdout | Stored, retrievable anytime |
| **Multiple users** | Conflicts possible | Isolated jobs |
| **CI/CD friendly** | No | Yes |

**In this module, we'll learn BOTH approaches!**

- **Exercises 1-8**: Interactive mode (learn the basics)
- **Exercise 9**: Ray Jobs (production approach)

---

[← Back to Main](../README.md) | [Next: Exercises →](exercises.md)
