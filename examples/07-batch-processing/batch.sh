#!/bin/bash
# Batch processing script for duct + datalad run demo

set -e  # Exit on error

INPUT_DIR="$1"
OUTPUT_DIR="$2"

if [ -z "$INPUT_DIR" ] || [ -z "$OUTPUT_DIR" ]; then
    echo "Usage: $0 <input_dir> <output_dir>" >&2
    exit 1
fi

# Create output directory
mkdir -p "$OUTPUT_DIR"

# Count files
file_count=$(ls -1 "$INPUT_DIR"/*.txt 2>/dev/null | wc -l)
echo "Processing $file_count files..."

# Process each file
count=0
for input_file in "$INPUT_DIR"/*.txt; do
    if [ ! -f "$input_file" ]; then
        continue
    fi
    
    count=$((count + 1))
    filename=$(basename "$input_file")
    output_file="$OUTPUT_DIR/$filename"
    
    # Process: convert to uppercase and add timestamp
    {
        echo "# Processed at: $(date)"
        cat "$input_file" | tr '[:lower:]' '[:upper:]'
    } > "$output_file"
    
    echo "  [$count/$file_count] $filename processed"
    
    # Simulate some processing time
    sleep 0.1
done

echo "Batch processing complete! Processed $count files."
