#!/usr/bin/env python3
"""
Word count example: Count words in multiple documents
Like having friends help you count words in different books!
"""

import ray
from collections import Counter
import time

ray.init(address='auto')

# Sample "documents" (imagine these are huge files)
documents = [
    "the quick brown fox jumps over the lazy dog",
    "the dog was lazy but the fox was quick",
    "quick brown dogs and lazy brown foxes",
    "the fox and the dog are friends now"
]

@ray.remote
def count_words(doc_id, text):
    """Count words in a piece of text"""
    print(f"Worker processing document {doc_id}: '{text[:30]}...'")
    time.sleep(0.5)  # Simulate some processing time
    words = text.lower().split()
    count = Counter(words)
    print(f"Worker finished document {doc_id}: found {len(count)} unique words")
    return count

print("=" * 60)
print("WORD COUNT EXAMPLE: Counting words across multiple documents")
print("=" * 60)
print(f"\nWe have {len(documents)} documents to process:")
for i, doc in enumerate(documents):
    print(f"  Doc {i+1}: '{doc}'")

print(f"\nEach worker will process one document in parallel...")
print("Watch the output - all workers start at the same time!\n")

start_time = time.time()

# Distribute work across Ray cluster
tasks = [count_words.remote(i+1, doc) for i, doc in enumerate(documents)]

# Collect results
word_counts = ray.get(tasks)

elapsed = time.time() - start_time

# Combine all counts
total_counts = Counter()
for count in word_counts:
    total_counts.update(count)

print("\n" + "=" * 60)
print("RESULTS")
print("=" * 60)
print(f"\nWord frequency (sorted by most common):")
for word, count in total_counts.most_common():
    print(f"  '{word}': {count} times")

print(f"\nTotal unique words: {len(total_counts)}")
print(f"Total time: {elapsed:.2f} seconds")
print("\n" + "=" * 60)
print("Ray made this fast by processing all documents in parallel!")
print("Without Ray, it would take ~2 seconds (4 docs × 0.5s each)")
print(f"With Ray, it took only ~{elapsed:.2f} seconds!")
print("=" * 60)
