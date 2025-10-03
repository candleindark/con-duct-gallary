#!/usr/bin/env python3
"""
Image processing simulation for duct + datalad run demo.

Processes text-based "images" to demonstrate memory patterns
without requiring image processing libraries.
"""

import argparse
import sys
import time
from pathlib import Path


def process_image(input_path: Path, output_path: Path) -> None:
    """Simulate image processing: read, transform, write."""
    # Read "image" (allocate memory)
    content = input_path.read_text()
    data = content * 10  # Simulate memory-intensive operation
    
    # Simulate processing time
    time.sleep(0.1)
    
    # Transform (simple manipulation)
    transformed = data.upper()
    
    # Write result
    output_path.write_text(transformed[:len(content)])  # Back to original size


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_dir", type=Path, help="Input directory")
    parser.add_argument("output_dir", type=Path, help="Output directory")
    
    args = parser.parse_args()
    
    # Ensure output directory exists
    args.output_dir.mkdir(parents=True, exist_ok=True)
    
    # Process all .txt files
    images = list(args.input_dir.glob("*.txt"))
    print(f"Processing {len(images)} images...")
    
    for i, img_path in enumerate(images, 1):
        output_path = args.output_dir / img_path.name
        process_image(img_path, output_path)
        print(f"  [{i}/{len(images)}] {img_path.name} → {output_path.name}")
    
    print(f"Complete! Processed {len(images)} images.")


if __name__ == "__main__":
    main()
