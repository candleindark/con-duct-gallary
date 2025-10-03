# Example 02: Data Transformation

**Category**: Data Processing  
**Difficulty**: Beginner  
**Duration**: ~10 seconds  
**Script Type**: Synthetic

## Overview

This example demonstrates how `duct` and `datalad run` work together for data transformation tasks. It reads a CSV file, applies transformations (filtering rows, adding computed columns), and writes a new CSV file. This pattern is common in data processing pipelines where you need to track both the resource cost of transformations AND maintain provenance of derived datasets.

The example highlights DataLad's input/output tracking (`-i` and `-o` flags) and shows how duct reveals I/O performance characteristics.

## DataLad Run Concept

In this example, `datalad run`:
- **Tracks the input dataset** (`-i data.csv`): Records the exact version of source data used
- **Tracks the output dataset** (`-o transformed.csv`): Commits the derived data
- **Links input to output**: Creates a provenance chain showing data.csv → transformed.csv
- **Enables data lineage**: You can trace back to see what transformation created each dataset

This is crucial for scientific reproducibility - you always know what source data produced what results.

## Duct Monitoring Value

Monitoring data transformation reveals:
- **I/O patterns**: Time spent reading vs processing vs writing
- **Memory usage**: How much data is held in memory during transformation
- **Processing throughput**: Rows per second, data bandwidth
- **Bottlenecks**: Whether you're I/O bound or CPU bound

For larger datasets, these insights help optimize transformations and plan resource allocation.

## Prerequisites

- duct >= 0.8.0: `pip install con-duct`
- DataLad >= 0.18.0: `pip install datalad`
- Python 3.10+: `python3 --version`

## Setup

```bash
# Navigate to this example
cd examples/02-data-transformation/

# Initialize DataLad dataset
datalad create -c text2git .
```

## Running the Example

```bash
# The complete command
duct --sample-interval 0.5 --report-interval 2 \
  datalad run -m "Transform data: filter and compute" \
  -i data.csv \
  -o transformed.csv \
  python transform.py data.csv transformed.csv
```

## Understanding the Command

### Duct Options
- `--sample-interval 0.5`: Measure resources every 0.5 seconds
- `--report-interval 2`: Report stats every 2 seconds

### DataLad Run Options
- `-m "Transform data: filter and compute"`: Describes the transformation
- `-i data.csv`: Input dataset (source data tracked for provenance)
- `-o transformed.csv`: Output dataset (derived data will be committed)

### The Command
- `python transform.py data.csv transformed.csv`: Runs the transformation

## Expected Output

### During Execution

```
[INFO] duct: Starting monitoring...
[INFO] datalad.run: Submitting python transform.py data.csv transformed.csv
Processing data.csv: 100 rows
Filtering: keeping 75 rows
Adding computed columns...
Writing transformed.csv
[INFO] duct: Sample 1: CPU 42.0%, RSS 52.3 MB
[INFO] duct: Sample 2: CPU 38.5%, RSS 53.1 MB
```

### Duct Summary

```
Summary: Exit Code: 0
Command: datalad run -m "Transform data: filter and compute" ...
Wall Clock Time: 3.567 sec
Memory Peak Usage (RSS): 55.2 MB
Memory Average Usage (RSS): 53.7 MB
CPU Peak Usage: 45.3%
Average CPU Usage: 40.1%
```

### DataLad Provenance

```bash
git log --oneline -1
# Output: def4567 [DATALAD RUNCMD] Transform data: filter and compute

git show
# Shows: data.csv (input), transformed.csv (output), exact command
```

## Verification

```bash
# Check output created
ls -lh transformed.csv
head transformed.csv

# See what changed
datalad diff --from HEAD~1
# Shows: data.csv used as input, transformed.csv created as output

# Compare data
wc -l data.csv transformed.csv
# Shows: 100 → 75 rows (filtering worked)
```

## Resource Insights

The duct logs reveal:

1. **I/O Dominates**: Most time spent reading/writing CSV files
2. **Memory Efficiency**: Processes data in chunks, not loading entire file
3. **CPU Patterns**: Spikes during computation, lower during I/O
4. **Throughput**: Can calculate rows/second from timing
5. **Scaling Indicators**: Memory usage shows if approach scales to larger files

## Variations

### Larger Dataset

```bash
# Generate larger input
python -c "
import csv
with open('large_data.csv', 'w') as f:
    writer = csv.writer(f)
    writer.writerow(['id', 'value'])
    for i in range(10000):
        writer.writerow([i, i * 2])
"

# Transform with monitoring
duct --sample-interval 0.5 --report-interval 5 \
  datalad run -m "Transform large dataset" \
  -i large_data.csv -o large_transformed.csv \
  python transform.py large_data.csv large_transformed.csv
```

### Compare Transformations

```bash
# Try different transformation
duct datalad run -m "Alternative transformation method" \
  -i data.csv -o alt_transformed.csv \
  python transform_v2.py data.csv alt_transformed.csv

# Compare resource usage between methods
con-duct ls .duct/logs/
```

## Key Takeaways

- **Input/Output Tracking**: `-i` and `-o` create explicit data lineage
- **Data Provenance**: Always know what source data created what results
- **I/O Monitoring**: Duct reveals read/write performance
- **Transformation Chains**: Can build pipelines where each step's provenance is tracked
- **Reproducible Derived Data**: `datalad rerun` can regenerate transformed.csv from data.csv

## Next Steps

- Try [Example 04: analysis-workflow](../04-analysis-workflow/): Build on transformation with analysis
- Try [Example 10: pipeline-step](../10-pipeline-step/): Chain multiple transformation steps
- Experiment: Modify the transformation logic, track different computations
- Read more: [DataLad Run Primer](../../docs/datalad-run-primer.md) on input/output specification
