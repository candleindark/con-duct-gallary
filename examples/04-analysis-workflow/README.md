# Example 04: Analysis Workflow

**Category**: Data Analysis  
**Difficulty**: Intermediate  
**Duration**: ~10 seconds  
**Script Type**: Synthetic

## Overview

Demonstrates monitoring data analysis tasks that involve statistical computations. Shows CPU-intensive operations and how duct reveals computation patterns.

## DataLad Run Concept

Tracks analysis input data and computed results, creating a provenance chain from raw data to statistical insights.

## Duct Monitoring Value

Reveals:
- **CPU usage patterns** during computation
- **Memory footprint** for data analysis
- **Computation time** for different statistical methods
- **Bottleneck identification** (I/O vs computation)

## Prerequisites

- duct >= 0.8.0, DataLad >= 0.18.0, Python 3.10+

## Setup

```bash
cd examples/04-analysis-workflow/
datalad create -c text2git .
```

## Running the Example

```bash
duct --sample-interval 0.5 --report-interval 1 \
  datalad run -m "Statistical analysis of dataset" \
  -i dataset/data.txt \
  -o results.txt \
  python analyze.py dataset/data.txt results.txt
```

## Key Takeaways

- CPU patterns during statistical computation
- Memory requirements for analysis
- Provenance of analytical results
- Reproducible statistical workflows

## Next Steps

- Try [Example 05: memory-intensive](../05-memory-intensive/): Larger computations
- Try [Example 10: pipeline-step](../10-pipeline-step/): Multi-step workflows
