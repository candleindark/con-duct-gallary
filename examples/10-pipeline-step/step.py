#!/usr/bin/env python3
"""Pipeline step script for duct + datalad run demo."""

import argparse
import json
from pathlib import Path


def preprocess(config_path: Path, output_path: Path) -> None:
    """Step 1: Preprocess data according to config."""
    config = json.loads(config_path.read_text())
    
    print(f"Preprocessing with config: {config}")
    
    result = f"Preprocessed data:\n"
    result += f"  Config: {config}\n"
    result += f"  Data prepared for transformation\n"
    
    output_path.write_text(result)
    print(f"Preprocessing complete → {output_path}")


def transform(input_path: Path, output_path: Path) -> None:
    """Step 2: Transform preprocessed data."""
    data = input_path.read_text()
    
    print(f"Transforming data from {input_path}")
    
    transformed = f"Transformed results:\n"
    transformed += f"  Input: {input_path.name}\n"
    transformed += data.upper()
    transformed += "\n  Transformation applied\n"
    
    output_path.write_text(transformed)
    print(f"Transformation complete → {output_path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--step", required=True, choices=["preprocess", "transform"])
    parser.add_argument("--config", type=Path, help="Config file (for preprocess)")
    parser.add_argument("--input", type=Path, help="Input file (for transform)")
    parser.add_argument("--output", type=Path, required=True)
    
    args = parser.parse_args()
    
    if args.step == "preprocess":
        if not args.config:
            parser.error("--config required for preprocess step")
        preprocess(args.config, args.output)
    elif args.step == "transform":
        if not args.input:
            parser.error("--input required for transform step")
        transform(args.input, args.output)


if __name__ == "__main__":
    main()
