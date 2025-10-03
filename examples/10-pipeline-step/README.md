# Example 10: Pipeline Step

**Category**: Workflow Components  
**Difficulty**: Advanced  
**Duration**: ~10 seconds  
**Script Type**: Real-World

## Overview

Demonstrates a single step in a multi-step pipeline. Shows how to chain `datalad run` commands where outputs of one step become inputs to the next.

## DataLad Run Concept

Pipeline steps create provenance chains:
- Step 1 output → Step 2 input → Step 3 input
- Each step records its transformation
- Complete lineage from raw data to final results
- Can rerun individual steps or entire pipeline

## Duct Monitoring Value

Pipeline monitoring helps:
- **Identify bottlenecks**: Which step is slowest?
- **Resource budgeting**: Total pipeline cost
- **Step comparison**: Which steps need optimization?
- **Reproducibility**: Rerun specific steps with monitoring

## Prerequisites

- duct >= 0.8.0, DataLad >= 0.18.0, Python 3.10+

## Setup

```bash
cd examples/10-pipeline-step/
datalad create -c text2git .
```

## Running the Example

```bash
# Step 1: Preprocessing
duct --sample-interval 0.5 --report-interval 1 \
  datalad run -m "Pipeline step 1: preprocess" \
  -i config.json \
  -o preprocessed.txt \
  python step.py --config config.json --step preprocess --output preprocessed.txt

# Step 2: Transform (uses output from step 1)
duct --sample-interval 0.5 --report-interval 1 \
  datalad run -m "Pipeline step 2: transform" \
  -i preprocessed.txt \
  -o transformed.txt \
  python step.py --step transform --input preprocessed.txt --output transformed.txt

# See the chain
git log --oneline
```

## Key Takeaways

- Chaining datalad run commands
- Each step tracked independently
- Output → Input chains preserved
- Individual step monitoring
- Pipeline-level provenance

## Next Steps

- Try [Example 02: data-transformation](../02-data-transformation/): Simple transformation
- Build multi-step pipelines with full provenance
