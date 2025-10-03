# Example 12: Rerun Demo

**Category**: Reproducibility  
**Difficulty**: Intermediate  
**Duration**: ~10 seconds  
**Script Type**: Synthetic

## Overview

Demonstrates DataLad's `rerun` capability combined with duct monitoring. Shows perfect reproducibility - re-executing the exact same computation and comparing resource usage across runs.

## DataLad Run Concept

This example showcases DataLad's killer feature:
- **Original run**: Execute with `datalad run`, recording everything
- **Perfect reproduction**: `datalad rerun` executes the identical command
- **Provenance chain**: Each rerun creates a new commit referencing the original
- **Verification**: Compare results to ensure identical output

## Duct Monitoring Value

Comparing duct logs across runs shows:
- **Consistency**: Do resources match between runs?
- **Variability**: How much do timings vary?
- **Optimization validation**: Did changes improve performance?
- **Regression detection**: Did performance degrade?

## Prerequisites

- duct >= 0.8.0, DataLad >= 0.18.0, Python 3.10+

## Setup

```bash
cd examples/12-rerun-demo/
datalad create -c text2git .
```

## Running the Example

### Initial Run

```bash
# Run with monitoring
duct --sample-interval 0.5 --report-interval 1 \
  datalad run -m "Initial analysis run" \
  -i data_input.txt \
  -o analysis_results.txt \
  python analysis.py data_input.txt analysis_results.txt

# Note the duct summary statistics
```

### Reproduce Exactly

```bash
# Rerun with monitoring (compares to original)
duct --sample-interval 0.5 --report-interval 1 \
  datalad rerun

# Compare duct summaries - should be very similar
```

### Verify Results

```bash
# Check git history
git log --oneline
# Shows: original run + rerun commit

# Compare results
datalad diff --from HEAD~1
# Shows: no differences (perfect reproduction)

# Compare duct logs
con-duct ls .duct/logs/
# See both runs with their resource usage
```

## Understanding Rerun

`datalad rerun` extracts the exact command from git history and executes it again:
- Same inputs (tracked by git)
- Same command (recorded in run record)
- Same environment (as close as possible)
- Result: Bit-for-bit identical outputs (for deterministic computations)

## Resource Comparison

```bash
# List all runs with resource stats
con-duct ls .duct/logs/

# Compare specific runs
con-duct pp .duct/logs/[first-run]_usage.jsonl | head -20
con-duct pp .duct/logs/[second-run]_usage.jsonl | head -20
```

You should see very similar resource usage patterns, demonstrating both computational and resource reproducibility.

## Key Takeaways

- **Perfect Reproducibility**: `datalad rerun` recreates exact execution
- **Resource Reproducibility**: Duct shows consistent resource patterns
- **Verification**: Compare outputs and resources to validate reproduction
- **Provenance Chain**: Git history shows lineage of reruns
- **Workflow Integration**: Combine provenance + monitoring for complete reproducibility

## Variations

### Rerun Specific Commit

```bash
# Run something new
duct datalad run -m "Modified analysis" \
  -i data_input.txt -o modified_results.txt \
  python analysis.py data_input.txt modified_results.txt --mode modified

# Rerun the original (not the latest)
duct datalad rerun HEAD~1
```

### Rerun Chain

```bash
# Rerun last 3 runs
duct datalad rerun --since HEAD~3
```

## Real-World Applications

- **Validate results**: Ensure computations are reproducible
- **Compare optimizations**: Did code changes improve performance?
- **Debug regressions**: Find when performance degraded
- **Verify environments**: Test if results match across systems
- **Share workflows**: Others can reproduce your exact computation

## Next Steps

- Experiment with multiple reruns, compare resource usage
- Try modifying input data and see how results change
- Use `datalad diff` to track what changed between runs
- Read [DataLad Run Primer](../../docs/datalad-run-primer.md) for advanced rerun features
