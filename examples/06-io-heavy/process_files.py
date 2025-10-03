#!/usr/bin/env python3
"""I/O-heavy file processing for duct + datalad run demo."""

import argparse
import time
from pathlib import Path


def process_file(input_path: Path, output_path: Path) -> int:
    """Process a single file: read, transform, write."""
    # Read entire file
    content = input_path.read_text()
    
    # Simple transformation (to simulate processing)
    transformed = content.upper()
    
    # Simulate some processing time
    time.sleep(0.1)
    
    # Write output
    output_path.write_text(transformed)
    
    return len(content)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_dir", type=Path)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()
    
    args.output_dir.mkdir(parents=True, exist_ok=True)
    
    files = list(args.input_dir.glob("*.txt"))
    print(f"Processing {len(files)} files...")
    
    total_bytes = 0
    for i, file_path in enumerate(files, 1):
        output_path = args.output_dir / file_path.name
        bytes_processed = process_file(file_path, output_path)
        total_bytes += bytes_processed
        print(f"  [{i}/{len(files)}] {file_path.name}: {bytes_processed:,} bytes")
    
    print(f"Complete! Processed {len(files)} files, {total_bytes:,} bytes total.")


if __name__ == "__main__":
    main()
