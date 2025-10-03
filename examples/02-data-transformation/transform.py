#!/usr/bin/env python3
"""
Data transformation script for duct + datalad run demo.

Reads a CSV file, applies transformations (filtering and computed columns),
and writes the result to a new CSV file.
"""

import argparse
import csv
import sys
from pathlib import Path


def transform_data(input_path: Path, output_path: Path) -> None:
    """Transform CSV data: filter rows and add computed columns."""
    try:
        # Read input
        with open(input_path, 'r') as f:
            reader = csv.DictReader(f)
            rows = list(reader)
        
        print(f"Processing {input_path}: {len(rows)} rows")
        
        # Filter: keep rows where value > 50
        filtered = [row for row in rows if float(row['value']) > 50]
        print(f"Filtering: keeping {len(filtered)} rows")
        
        # Add computed column: squared value
        print("Adding computed columns...")
        for row in filtered:
            row['value_squared'] = float(row['value']) ** 2
        
        # Write output
        print(f"Writing {output_path}")
        with open(output_path, 'w', newline='') as f:
            if filtered:
                fieldnames = list(filtered[0].keys())
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(filtered)
        
        print(f"Transformation complete: {len(filtered)} rows written")
        
    except FileNotFoundError:
        print(f"Error: Input file '{input_path}' not found", file=sys.stderr)
        sys.exit(1)
    except KeyError as e:
        print(f"Error: Missing expected column {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error during transformation: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "input_csv",
        type=Path,
        help="Input CSV file"
    )
    parser.add_argument(
        "output_csv",
        type=Path,
        help="Output CSV file for transformed data"
    )
    
    args = parser.parse_args()
    
    transform_data(args.input_csv, args.output_csv)


if __name__ == "__main__":
    main()
