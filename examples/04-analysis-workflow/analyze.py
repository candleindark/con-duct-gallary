#!/usr/bin/env python3
"""Statistical analysis script for duct + datalad run demo."""

import argparse
import statistics
from pathlib import Path


def analyze_data(input_path: Path, output_path: Path) -> None:
    """Perform statistical analysis on numerical data."""
    # Read numbers
    numbers = [float(line.strip()) for line in input_path.read_text().splitlines() if line.strip()]
    
    print(f"Analyzing {len(numbers)} data points...")
    
    # Compute statistics
    mean_val = statistics.mean(numbers)
    median_val = statistics.median(numbers)
    stdev_val = statistics.stdev(numbers)
    min_val = min(numbers)
    max_val = max(numbers)
    
    # Write results
    output_path.write_text(f"""Statistical Analysis Results
============================
Count: {len(numbers)}
Mean: {mean_val:.2f}
Median: {median_val:.2f}
Std Dev: {stdev_val:.2f}
Min: {min_val:.2f}
Max: {max_val:.2f}
Range: {max_val - min_val:.2f}
""")
    print(f"Analysis complete. Results written to {output_path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_file", type=Path)
    parser.add_argument("output_file", type=Path)
    args = parser.parse_args()
    analyze_data(args.input_file, args.output_file)


if __name__ == "__main__":
    main()
