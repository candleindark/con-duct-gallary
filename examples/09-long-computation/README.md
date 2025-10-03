# Example 09: Long-Running Computation

**Category**: Long-Running Tasks  
**Difficulty**: Intermediate  
**Duration**: 1-2 minutes ⏱️  
**Script Type**: Synthetic

## Overview

Demonstrates monitoring long-running computations. Shows how duct's `--report-interval` provides periodic updates during extended tasks.

## DataLad Run Concept

Long-running tasks still get complete provenance tracking, regardless of duration. The run record captures the full execution.

## Duct Monitoring Value

For long tasks, monitoring shows:
- **Progress tracking**: Periodic resource reports
- **Resource stability**: Does memory/CPU stay constant or drift?
- **Trend analysis**: Resource usage over time
- **Optimization opportunities**: Where time is spent

## Prerequisites

- duct >= 0.8.0, DataLad >= 0.18.0, Python 3.10+

## Setup

```bash
cd examples/09-long-computation/
datalad create -c text2git .
```

## Running the Example

```bash
duct --sample-interval 1 --report-interval 10 \
  datalad run -m "Long computation (60 seconds)" \
  -o long_results.txt \
  python long_task.py --duration 60 --output long_results.txt
```

## Understanding Report Intervals

With `--report-interval 10`, you'll see updates every 10 seconds during the 60-second task, providing progress visibility.

## Key Takeaways

- Periodic reporting for long tasks
- Resource usage trends over time
- Progress monitoring
- Planning for extended computations

## Next Steps

- Modify `--duration` to experiment with different run times
- Try [Example 12: rerun-demo](../12-rerun-demo/): Reproduce long computations
