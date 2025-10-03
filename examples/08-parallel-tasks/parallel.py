#!/usr/bin/env python3
"""Parallel computation demo for duct + datalad run."""

import argparse
import multiprocessing as mp
import time
from pathlib import Path


def compute_task(task_id: int) -> tuple:
    """Simulate CPU-intensive task."""
    print(f"  Worker {task_id}: Starting computation...")
    
    # CPU-intensive work
    result = sum(i ** 2 for i in range(1000000))
    
    time.sleep(0.5)  # Simulate some work
    
    print(f"  Worker {task_id}: Complete")
    return (task_id, result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4, help="Number of parallel workers")
    parser.add_argument("--output", type=Path, default=Path("results.txt"))
    args = parser.parse_args()
    
    print(f"Starting parallel computation with {args.workers} workers...")
    
    # Create pool and run tasks
    with mp.Pool(processes=args.workers) as pool:
        results = pool.map(compute_task, range(args.workers))
    
    # Write results
    output = f"Parallel Computation Results\n"
    output += f"Workers: {args.workers}\n"
    output += f"Tasks completed: {len(results)}\n"
    for task_id, result in results:
        output += f"  Task {task_id}: {result}\n"
    
    args.output.write_text(output)
    print(f"Results written to {args.output}")


if __name__ == "__main__":
    main()
