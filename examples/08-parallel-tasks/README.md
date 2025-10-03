# Example 08: Parallel Tasks

**Category**: Parallel Computing  
**Difficulty**: Advanced  
**Duration**: ~15 seconds  
**Script Type**: Synthetic

## Overview

Demonstrates monitoring parallel computation using Python's multiprocessing. Shows how duct tracks multi-core CPU usage and memory across parallel workers.

## DataLad Run Concept

Even parallel computations are tracked as single provenance records, capturing the entire parallel operation.

## Duct Monitoring Value

Parallel processing monitoring reveals:
- **Multi-core CPU usage**: See all cores being utilized
- **Peak CPU percentage**: Can exceed 100% with multiple cores
- **Memory per worker**: Total memory across all processes
- **Parallelization efficiency**: Speedup vs overhead

## Prerequisites

- duct >= 0.8.0, DataLad >= 0.18.0, Python 3.10+

## Setup

```bash
cd examples/08-parallel-tasks/
datalad create -c text2git .
```

## Running the Example

```bash
duct --sample-interval 0.5 --report-interval 1 \
  datalad run -m "Parallel computation with 4 workers" \
  -o results.txt \
  python parallel.py --workers 4 --output results.txt
```

## Key Takeaways

- Multi-core CPU monitoring
- Process tree tracking
- Parallel memory usage
- Efficiency metrics

## Next Steps

- Try [Example 07: batch-processing](../07-batch-processing/): Compare sequential vs parallel
