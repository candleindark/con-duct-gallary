# Example 07: Batch Processing

**Category**: Batch Operations  
**Difficulty**: Intermediate  
**Duration**: ~20 seconds  
**Script Type**: Real-World

## Overview

Demonstrates batch file processing using a shell script. Shows how duct monitors shell-based workflows and tracks iteration overhead.

## DataLad Run Concept

Tracks batch script execution with multiple inputs and outputs, preserving the complete batch operation in provenance.

## Duct Monitoring Value

Batch processing monitoring shows:
- **Iteration overhead**: Cost per file vs total cost
- **Resource patterns**: Does memory accumulate or release between files?
- **Shell overhead**: Bash process management costs
- **Throughput**: Overall batch efficiency

## Prerequisites

- duct >= 0.8.0, DataLad >= 0.18.0, Bash

## Setup

```bash
cd examples/07-batch-processing/
datalad create -c text2git .
```

## Running the Example

```bash
duct --sample-interval 0.5 --report-interval 2 \
  datalad run -m "Batch process all input files" \
  -i 'inputs/*.txt' \
  -o 'outputs/*.txt' \
  bash batch.sh inputs outputs
```

## Key Takeaways

- Shell script monitoring with duct
- Batch iteration efficiency
- Resource accumulation patterns
- Real-world batch processing insights

## Next Steps

- Try [Example 08: parallel-tasks](../08-parallel-tasks/): Parallel instead of sequential
