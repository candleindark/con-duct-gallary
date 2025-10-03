# Example 06: I/O-Heavy Operations

**Category**: I/O Operations  
**Difficulty**: Intermediate  
**Duration**: ~15 seconds  
**Script Type**: Synthetic

## Overview

Demonstrates monitoring I/O-intensive tasks - reading and writing multiple files. Shows how duct reveals I/O bottlenecks vs computation bottlenecks.

## DataLad Run Concept

Tracks batch file operations with input/output globs, preserving provenance for entire file processing batches.

## Duct Monitoring Value

I/O monitoring reveals:
- **Time in I/O**: CPU low, wall-clock time high = I/O bound
- **Throughput**: Files/second, bytes/second
- **Memory usage**: Buffering strategies
- **Scalability**: How performance changes with file count

## Prerequisites

- duct >= 0.8.0, DataLad >= 0.18.0, Python 3.10+

## Setup

```bash
cd examples/06-io-heavy/
datalad create -c text2git .
```

## Running the Example

```bash
duct --sample-interval 0.5 --report-interval 2 \
  datalad run -m "Process large files batch" \
  -i 'large_files/*.txt' \
  -o 'processed/*.txt' \
  python process_files.py large_files/ processed/
```

## Key Takeaways

- I/O-bound vs CPU-bound identification
- Throughput measurement
- Batch processing efficiency
- Storage subsystem performance insights

## Next Steps

- Try [Example 07: batch-processing](../07-batch-processing/): Shell-based batch operations
- Compare different I/O strategies
