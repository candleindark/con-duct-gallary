# Example 03: Image Processing

**Category**: Image Operations  
**Difficulty**: Intermediate  
**Duration**: ~15 seconds  
**Script Type**: Synthetic

## Overview

This example demonstrates monitoring image processing operations with `duct datalad run`. While we use simple text-based "images" to avoid external dependencies, the patterns apply to real image processing with PIL/Pillow, OpenCV, or scientific imaging libraries.

The example shows how memory usage patterns differ when processing multiple files and how duct helps identify memory-intensive operations.

## DataLad Run Concept

In this example, `datalad run`:
- **Tracks multiple inputs** (`-i 'images/*.txt'`): Uses glob pattern for batch inputs
- **Tracks multiple outputs** (`-o 'processed/*.txt'`): Batch output tracking
- **Records batch processing**: Shows provenance for entire batch operation
- **Handles file collections**: Not just single files but groups of related data

## Duct Monitoring Value

Image processing monitoring reveals:
- **Memory spikes**: Loading images into memory causes peaks
- **Per-image costs**: Memory per image, processing time per image
- **Batch efficiency**: Overhead of processing multiple files
- **Memory management**: Whether images are held in memory or processed sequentially

## Prerequisites

- duct >= 0.8.0: `pip install con-duct`
- DataLad >= 0.18.0: `pip install datalad`
- Python 3.10+: `python3 --version`

## Setup

```bash
cd examples/03-image-processing/
datalad create -c text2git .
```

## Running the Example

```bash
duct --sample-interval 0.5 --report-interval 2 \
  datalad run -m "Process images: resize and filter" \
  -i 'images/*.txt' \
  -o 'processed/*.txt' \
  python process_images.py images/ processed/
```

## Understanding the Command

### Duct Options
- `--sample-interval 0.5`: Frequent sampling to catch memory spikes
- `--report-interval 2`: Regular progress updates

### DataLad Run Options
- `-m "Process images: resize and filter"`: Describes batch operation
- `-i 'images/*.txt'`: Track all input "images" (glob pattern)
- `-o 'processed/*.txt'`: Track all processed outputs

### The Command
- `python process_images.py images/ processed/`: Process all images in directory

## Expected Output

### Duct Summary

```
Summary: Exit Code: 0
Wall Clock Time: 4.123 sec
Memory Peak Usage (RSS): 68.7 MB
Memory Average Usage (RSS): 61.3 MB
CPU Peak Usage: 52.4%
Average CPU Usage: 45.8%
```

## Resource Insights

1. **Memory Peaks**: Spikes when loading each "image"
2. **Sequential Processing**: Memory rises, processes, releases - repeating pattern
3. **Batch Efficiency**: Amortized overhead across multiple files
4. **Scalability**: Indicates if approach works for larger image sets

## Key Takeaways

- **Glob Patterns**: Use wildcards for batch input/output tracking
- **Memory Patterns**: See allocation/deallocation cycles for each file
- **Batch Operations**: Track entire collections with single run command
- **Resource Planning**: Understand per-image costs to estimate large batches

## Next Steps

- Try [Example 06: io-heavy](../06-io-heavy/): More batch file processing
- Try [Example 07: batch-processing](../07-batch-processing/): Shell-based batch operations
