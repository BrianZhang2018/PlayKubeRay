#!/usr/bin/env python3
"""
Simple Ray example: Distribute a task across workers
This is like having friends help you count!
"""

import ray
import time

# Connect to Ray cluster
ray.init(address='auto')

print(f"Ray cluster has {ray.cluster_resources()['CPU']} CPUs available")
print("=" * 50)

# Define a simple task
@ray.remote
def count_slowly(name, max_count):
    """Count to max_count slowly - simulates work"""
    print(f"{name} starting to count to {max_count}...")
    result = 0
    for i in range(max_count):
        result += i
        time.sleep(0.1)  # Simulate slow work
    print(f"{name} finished! Result: {result}")
    return result

# WITHOUT Ray (sequential - one at a time)
print("\n1. WITHOUT Ray (slow way - one friend at a time):")
print("   Running 4 tasks sequentially...")
start = time.time()

# Simulate sequential execution
results_slow = []
for i in range(4):
    # Note: We're calling .remote() but getting results immediately
    # This simulates what would happen without Ray
    task = count_slowly.remote(f"Sequential-Worker-{i}", 10)
    results_slow.append(ray.get(task))  # Wait for each one before starting next

elapsed_slow = time.time() - start
print(f"   Time taken: {elapsed_slow:.2f} seconds")
print(f"   Results: {results_slow}")

# WITH Ray (parallel - all friends work together!)
print("\n2. WITH Ray (fast way - all friends work together!):")
print("   Running 4 tasks in parallel...")
start = time.time()

# Start all tasks at once
tasks = [count_slowly.remote(f"Parallel-Worker-{i}", 10) for i in range(4)]

# Wait for all to finish
results_fast = ray.get(tasks)

elapsed_fast = time.time() - start
print(f"   Time taken: {elapsed_fast:.2f} seconds")
print(f"   Results: {results_fast}")

print("\n" + "=" * 50)
print(f"Speed improvement: {elapsed_slow / elapsed_fast:.2f}x faster!")
print(f"Total sum (sequential): {sum(results_slow)}")
print(f"Total sum (parallel): {sum(results_fast)}")
print("\nSee the difference? Ray did it much faster!")
print("All workers ran at the same time (parallel)!")
print("=" * 50)
