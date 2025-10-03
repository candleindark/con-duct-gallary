#!/usr/bin/env python3
"""
Basic word counting script for duct + datalad run demo.

This script reads a text file, counts the words, and writes the count
to an output file. It's intentionally simple to demonstrate the basic
pattern of monitored, reproducible computation.
"""

import argparse
import sys
from pathlib import Path


def count_words(input_path: Path) -> int:
    """Count words in a text file."""
    try:
        text = input_path.read_text()
        words = text.split()
        return len(words)
    except FileNotFoundError:
        print(f"Error: Input file '{input_path}' not found", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}", file=sys.stderr)
        sys.exit(1)


def write_result(output_path: Path, count: int) -> None:
    """Write word count to output file."""
    try:
        output_path.write_text(f"Word count: {count}\n")
    except Exception as e:
        print(f"Error writing output: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "input_file",
        type=Path,
        help="Input text file to count words in"
    )
    parser.add_argument(
        "output_file",
        type=Path,
        help="Output file to write word count to"
    )
    
    args = parser.parse_args()
    
    # Count words
    word_count = count_words(args.input_file)
    
    # Write result
    write_result(args.output_file, word_count)
    
    # Confirm success
    print(f"Counted {word_count} words from {args.input_file}")
    print(f"Result written to {args.output_file}")


if __name__ == "__main__":
    main()
