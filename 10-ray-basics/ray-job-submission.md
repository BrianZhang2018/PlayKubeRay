# Ray Job Submission - Detailed Guide

This guide explains Ray Jobs in depth - the production way to run Ray applications.

## What Are Ray Jobs?

Ray Jobs is a framework for submitting and managing Ray applications. Instead of running code directly in pods, you submit jobs that Ray manages for you.

---

## Architecture

```
Your Mac                    Ray Cluster
  ↓                             ↓
ray CLI ──submit job──→ Ray Job Server (port 8265)
                             ↓
                        Schedules job on Ray workers
                             ↓
                        Job runs & produces output
                             ↓
Your Mac ←─get logs─── Ray Job Server
```

---

## Key Components

### 1. Ray Job Server
- Runs on Ray Head (port 8265, same as dashboard)
- Receives job submissions
- Manages job lifecycle
- Stores logs and metadata

### 2. Ray CLI
- Command-line tool on your laptop
- Submits jobs to the server
- Queries job status
- Retrieves logs

### 3. Job Runtime Environment
- Can specify Python dependencies
- Working directory uploaded to cluster
- Environment variables

---

## Common ray job Commands

### Submit a Job
```bash
ray job submit \
  --address http://localhost:8265 \
  --working-dir /path/to/code \
  -- python my_script.py
```

### List All Jobs
```bash
ray job list --address http://localhost:8265
```

### Get Job Status
```bash
ray job status --address http://localhost:8265 <job-id>
```

### View Job Logs
```bash
ray job logs --address http://localhost:8265 <job-id>
```

### Follow Job Logs (Real-time)
```bash
ray job logs --address http://localhost:8265 <job-id> --follow
```

### Stop a Job
```bash
ray job stop --address http://localhost:8265 <job-id>
```

### Delete Job Metadata
```bash
ray job delete --address http://localhost:8265 <job-id>
```

---

## Advanced Usage

### Specify Runtime Environment

```bash
ray job submit \
  --address http://localhost:8265 \
  --runtime-env-json '{"pip": ["pandas", "numpy"]}' \
  -- python data_processing.py
```

### Pass Environment Variables

```bash
ray job submit \
  --address http://localhost:8265 \
  --runtime-env-json '{"env_vars": {"MY_VAR": "value"}}' \
  -- python my_script.py
```

### Set Job Metadata

```bash
ray job submit \
  --address http://localhost:8265 \
  --metadata '{"team": "ml", "project": "forecasting"}' \
  -- python train_model.py
```

### Submit with Specific Entrypoint

```bash
ray job submit \
  --address http://localhost:8265 \
  --entrypoint "python -m my_package.main" \
  --working-dir .
```

---

## Job Lifecycle

```
PENDING → RUNNING → SUCCEEDED
                  ↓
                FAILED
                  ↓
                STOPPED
```

- **PENDING**: Job accepted, waiting to start
- **RUNNING**: Job is executing
- **SUCCEEDED**: Job completed successfully
- **FAILED**: Job encountered an error
- **STOPPED**: Job was manually stopped

---

## Best Practices

### 1. Use Working Directory
Always specify `--working-dir` so your code is uploaded:

```bash
ray job submit \
  --address http://localhost:8265 \
  --working-dir ./my_project \
  -- python main.py
```

### 2. Add Metadata for Tracking
Tag jobs with metadata:

```bash
ray job submit \
  --address http://localhost:8265 \
  --metadata '{"user": "alice", "experiment": "v2"}' \
  -- python experiment.py
```

### 3. Specify Dependencies
Declare Python packages in runtime env:

```bash
ray job submit \
  --address http://localhost:8265 \
  --runtime-env-json '{"pip": ["torch==2.0.0", "transformers"]}' \
  -- python train.py
```

### 4. Use Job IDs for Automation
Save job IDs in CI/CD:

```bash
JOB_ID=$(ray job submit --address http://localhost:8265 -- python job.py | grep 'Job' | awk '{print $2}')
echo "Submitted job: $JOB_ID"

# Wait for completion
ray job logs --address http://localhost:8265 $JOB_ID --follow
```

---

## Integration with CI/CD

### Example GitHub Actions Workflow

```yaml
name: Run Ray Job

on: [push]

jobs:
  ray-job:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2

      - name: Install Ray CLI
        run: pip install -U "ray[default]"

      - name: Port Forward to Ray Cluster
        run: |
          kubectl port-forward service/ray-dashboard 8265:8265 &
          sleep 5

      - name: Submit Ray Job
        run: |
          ray job submit \
            --address http://localhost:8265 \
            --working-dir . \
            -- python main.py
```

---

## Debugging Failed Jobs

### Check Job Status
```bash
ray job status --address http://localhost:8265 <job-id>
```

### View Full Logs
```bash
ray job logs --address http://localhost:8265 <job-id>
```

### Common Issues

**Issue: Connection refused**
- Solution: Ensure port-forward is running
- Check: `kubectl port-forward service/ray-dashboard 8265:8265`

**Issue: Job stuck in PENDING**
- Solution: Check if Ray workers are healthy
- Check: `kubectl get pods -l app=ray`

**Issue: Import errors in job**
- Solution: Specify dependencies in runtime environment
- Use: `--runtime-env-json '{"pip": ["package-name"]}'`

---

## Job vs Interactive Comparison

| Feature | Interactive (`kubectl exec`) | Ray Jobs (`ray job submit`) |
|---------|------------------------------|------------------------------|
| Setup | Just kubectl | Needs Ray CLI + port-forward |
| Job tracking | None | Automatic (job ID) |
| Logs | Terminal only | Stored on server |
| Multiple runs | Manual | Automatic isolation |
| CI/CD | Difficult | Easy |
| Async execution | No | Yes |
| Production ready | No | Yes |

---

## Example: Production ML Pipeline

```bash
# 1. Submit data preprocessing job
PREPROCESS_JOB=$(ray job submit \
  --address http://localhost:8265 \
  --working-dir ./pipeline \
  -- python preprocess.py | grep 'Job' | awk '{print $2}')

# 2. Wait for preprocessing to complete
ray job logs --address http://localhost:8265 $PREPROCESS_JOB --follow

# 3. Submit training job
TRAIN_JOB=$(ray job submit \
  --address http://localhost:8265 \
  --working-dir ./pipeline \
  --runtime-env-json '{"pip": ["torch", "transformers"]}' \
  -- python train.py | grep 'Job' | awk '{print $2}')

# 4. Monitor training
ray job logs --address http://localhost:8265 $TRAIN_JOB --follow

# 5. Check final status
ray job status --address http://localhost:8265 $TRAIN_JOB
```

---

## REST API (Alternative to CLI)

You can also submit jobs via REST API:

```bash
# Submit job
curl -X POST http://localhost:8265/api/jobs/ \
  -H "Content-Type: application/json" \
  -d '{
    "entrypoint": "python main.py",
    "runtime_env": {"working_dir": "."}
  }'

# Get job status
curl http://localhost:8265/api/jobs/<job-id>

# Get job logs
curl http://localhost:8265/api/jobs/<job-id>/logs
```

---

## Summary

Ray Jobs provide:
- ✅ Automated job management
- ✅ Persistent logging
- ✅ Job isolation
- ✅ Easy CI/CD integration
- ✅ Production-ready workflow

**Use Ray Jobs for all production workloads!**

---

[← Back to Exercises](exercises.md) | [← Back to Ray Basics](README.md)
