#!/usr/bin/env python3
"""Analysis script for rerun demo."""

import argparse
import hashlib
import time
from pathlib import Path


def analyze_data(input_path: Path, output_path: Path, mode: str = "standard") -> None:
    """Perform deterministic analysis on input data."""
    # Read input
    data = input_path.read_text()
    
    print(f"Analyzing data in {mode} mode...")
    
    # Deterministic computation (same input = same output)
    lines = data.strip().split('\n')
    word_count = sum(len(line.split()) for line in lines)
    char_count = sum(len(line) for line in lines)
    
    # Checksum for verification
    checksum = hashlib.md5(data.encode()).hexdigest()
    
    # Simulate computation time
    time.sleep(0.5)
    
    # More computation
    avg_words_per_line = word_count / len(lines) if lines else 0
    
    # Write deterministic results
    results = f"""Analysis Results ({mode} mode)
================================
Input file: {input_path.name}
Input checksum: {checksum}

Statistics:
  Lines: {len(lines)}
  Total words: {word_count}
  Total characters: {char_count}
  Avg words/line: {avg_words_per_line:.2f}

Note: This analysis is deterministic.
Same input will always produce identical output.
"""
    
    output_path.write_text(results)
    print(f"Analysis complete → {output_path}")
    print(f"Checksum: {checksum}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_file", type=Path)
    parser.add_argument("output_file", type=Path)
    parser.add_argument("--mode", default="standard", choices=["standard", "modified"])
    
    args = parser.parse_args()
    
    analyze_data(args.input_file, args.output_file, args.mode)


if __name__ == "__main__":
    main()
