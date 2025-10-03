# Example 05: Memory-Intensive Computation

**Category**: Resource Management  
**Difficulty**: Intermediate  
**Duration**: ~10 seconds  
**Script Type**: Synthetic

## Overview

Demonstrates monitoring memory-intensive computations. The script allocates significant memory to show how duct tracks peak and average memory usage.

## DataLad Run Concept

Even computations without explicit input files benefit from provenance tracking - records what computation was run, when, and with what parameters.

## Duct Monitoring Value

This example specifically demonstrates:
- **Peak memory (RSS)**: Maximum memory allocated
- **Average memory**: Typical memory footprint
- **Memory patterns**: Allocation and deallocation cycles
- **Virtual memory (VSZ)**: Total address space used

## Prerequisites

- duct >= 0.8.0, DataLad >= 0.18.0, Python 3.10+

## Setup

```bash
cd examples/05-memory-intensive/
datalad create -c text2git .
```

## Running the Example

```bash
duct --sample-interval 0.2 --report-interval 1 \
  datalad run -m "Memory-intensive computation (100MB)" \
  -o memory_report.txt \
  python compute.py --size 100 --output memory_report.txt
```

## Understanding Memory Metrics

- **RSS (Resident Set Size)**: Actual physical memory used
- **VSZ (Virtual Size)**: Total virtual memory allocated
- **Peak vs Average**: Peak shows maximum, average shows typical usage

## Key Takeaways

- Peak memory tracking for capacity planning
- Memory usage patterns over time
- Difference between physical and virtual memory
- Resource requirements for scaling

## Next Steps

- Try [Example 08: parallel-tasks](../08-parallel-tasks/): Multi-process memory
- Experiment with different `--size` values to see memory scaling
