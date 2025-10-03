#!/usr/bin/env python3
"""
Memory-intensive computation for duct + datalad run demo.

Allocates configurable amount of memory to demonstrate resource tracking.
"""

import argparse
import time
from pathlib import Path


def allocate_memory(size_mb: int) -> list:
    """Allocate specified amount of memory (in MB)."""
    # Each element is ~8 bytes (float), so we need size_mb * 1024 * 1024 / 8 elements
    num_elements = size_mb * 1024 * 1024 // 8
    print(f"Allocating ~{size_mb}MB of memory...")
    data = [float(i) for i in range(num_elements)]
    print(f"Allocated {len(data):,} elements (~{size_mb}MB)")
    return data


def compute_on_data(data: list) -> float:
    """Perform computation on allocated data."""
    print("Performing computation...")
    # Compute sum (CPU-intensive for large lists)
    result = sum(data) / len(data)
    print(f"Computation complete. Result: {result:.2f}")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--size",
        type=int,
        default=50,
        help="Amount of memory to allocate in MB (default: 50)"
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("memory_report.txt"),
        help="Output file for computation report"
    )
    parser.add_argument(
        "--duration",
        type=int,
        default=3,
        help="How long to hold memory in seconds (default: 3)"
    )
    
    args = parser.parse_args()
    
    print(f"Memory-intensive computation started")
    print(f"Target allocation: {args.size}MB")
    
    # Allocate memory
    data = allocate_memory(args.size)
    
    # Perform computation
    result = compute_on_data(data)
    
    # Hold memory for specified duration (so duct can sample it)
    print(f"Holding memory for {args.duration} seconds...")
    time.sleep(args.duration)
    
    # Write report
    report = f"""Memory-Intensive Computation Report
===================================
Target memory allocation: {args.size}MB
Elements allocated: {len(data):,}
Computation result: {result:.2f}
Duration: {args.duration}s

Peak memory usage should be visible in duct logs.
"""
    
    args.output.write_text(report)
    print(f"Report written to {args.output}")
    
    # Clear memory (explicit)
    data = None
    print("Memory released. Computation complete.")


if __name__ == "__main__":
    main()
