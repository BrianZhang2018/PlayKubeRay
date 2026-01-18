#!/usr/bin/env python3
"""
Ray Job Submission Example
This script will be submitted as a Ray Job (not run interactively)
"""

import ray
import time
from collections import Counter

# Initialize Ray (will connect to the cluster automatically)
ray.init()

print("=" * 60)
print("RAY JOB EXAMPLE: Processing data as a submitted job")
print("=" * 60)
print(f"\nRay cluster resources: {ray.cluster_resources()}")
print(f"Number of nodes: {len(ray.nodes())}")

# Define a distributed task
@ray.remote
def process_document(doc_id, text):
    """Simulate document processing"""
    print(f"[Worker] Processing document {doc_id}...")
    time.sleep(1)  # Simulate work

    # Count words
    words = text.lower().split()
    word_count = len(words)
    unique_words = len(set(words))

    result = {
        'doc_id': doc_id,
        'total_words': word_count,
        'unique_words': unique_words,
        'most_common': Counter(words).most_common(3)
    }

    print(f"[Worker] Finished document {doc_id}: {word_count} words")
    return result

# Sample documents to process
documents = [
    "The quick brown fox jumps over the lazy dog",
    "A journey of a thousand miles begins with a single step",
    "To be or not to be that is the question",
    "All that glitters is not gold",
    "The early bird catches the worm",
]

print(f"\nProcessing {len(documents)} documents in parallel...")
print("-" * 60)

start_time = time.time()

# Submit all tasks in parallel
tasks = [process_document.remote(i+1, doc) for i, doc in enumerate(documents)]

# Wait for all results
results = ray.get(tasks)

elapsed = time.time() - start_time

# Print results
print("\n" + "=" * 60)
print("RESULTS")
print("=" * 60)

for result in results:
    print(f"\nDocument {result['doc_id']}:")
    print(f"  Total words: {result['total_words']}")
    print(f"  Unique words: {result['unique_words']}")
    print(f"  Top 3 words: {result['most_common']}")

print("\n" + "=" * 60)
print(f"Total processing time: {elapsed:.2f} seconds")
print(f"Average time per document: {elapsed/len(documents):.2f} seconds")
print("=" * 60)
print("\nJob completed successfully!")
print("This job ran independently via Ray Job submission.")
print("=" * 60)
