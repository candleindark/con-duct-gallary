#!/usr/bin/env python3
"""Long-running computation for duct + datalad run demo."""

import argparse
import time
from pathlib import Path


def long_computation(duration: int, output_path: Path) -> None:
    """Simulate a long-running computation with periodic progress."""
    print(f"Starting long computation ({duration} seconds)...")
    
    start_time = time.time()
    iterations = 0
    
    while time.time() - start_time < duration:
        # Simulate work
        _ = sum(i ** 2 for i in range(100000))
        iterations += 1
        
        # Progress update every few seconds
        elapsed = time.time() - start_time
        if int(elapsed) % 10 == 0 and elapsed > 0:
            remaining = duration - elapsed
            print(f"Progress: {elapsed:.0f}s / {duration}s ({elapsed/duration*100:.0f}%) - {remaining:.0f}s remaining")
        
        time.sleep(0.1)
    
    elapsed = time.time() - start_time
    
    # Write results
    output_path.write_text(f"""Long Computation Results
========================
Target duration: {duration}s
Actual duration: {elapsed:.2f}s
Iterations completed: {iterations}
Avg iterations/sec: {iterations/elapsed:.2f}

This demonstrates monitoring of extended computational tasks.
""")
    
    print(f"Computation complete after {elapsed:.2f}s ({iterations} iterations)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--duration", type=int, default=60, help="Duration in seconds")
    parser.add_argument("--output", type=Path, default=Path("long_results.txt"))
    args = parser.parse_args()
    
    long_computation(args.duration, args.output)


if __name__ == "__main__":
    main()
