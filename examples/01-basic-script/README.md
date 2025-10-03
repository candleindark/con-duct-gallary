# Example 01: Basic Script

**Category**: Basic Usage  
**Difficulty**: Beginner  
**Duration**: ~5 seconds  
**Script Type**: Synthetic

## Overview

This is the simplest possible example of combining `duct` and `datalad run`. It demonstrates the basic command pattern and shows how both tools work together to provide resource monitoring and provenance tracking for a straightforward Python computation.

The script reads an input file, performs a simple calculation (word count), and writes the result to an output file. While the computation itself is trivial, this example clearly shows the mechanics of the `duct datalad run` integration without additional complexity.

## DataLad Run Concept

In this example, `datalad run`:
- **Tracks the input file** (`-i input.txt`): Records its state/version
- **Tracks the output file** (`-o output.txt`): Automatically commits it after the command succeeds
- **Records the command**: Stores the exact Python invocation in git history
- **Creates a run record**: Enables perfect reproduction via `datalad rerun`

## Duct Monitoring Value

Monitoring this simple task shows:
- **Baseline resource usage**: Python interpreter startup cost
- **I/O patterns**: Reading input, writing output
- **Execution time**: How long even simple operations take
- **Memory footprint**: Python's base memory requirement

This establishes a performance baseline that helps you understand overhead for more complex tasks.

## Prerequisites

- duct >= 0.8.0: `pip install con-duct`
- DataLad >= 0.18.0: `pip install datalad`
- Python 3.10+: `python3 --version`

## Setup

```bash
# Navigate to this example
cd examples/01-basic-script/

# Initialize DataLad dataset
datalad create -c text2git .
```

## Running the Example

```bash
# The complete command
duct --sample-interval 0.5 --report-interval 1 \
  datalad run -m "Count words in input file" \
  -i input.txt \
  -o output.txt \
  python script.py input.txt output.txt
```

## Understanding the Command

### Duct Options
- `--sample-interval 0.5`: Measure resources every 0.5 seconds (high precision for short task)
- `--report-interval 1`: Report stats every 1 second (for this 5-second task)

### DataLad Run Options
- `-m "Count words in input file"`: Descriptive commit message
- `-i input.txt`: Declares input file (provenance tracking)
- `-o output.txt`: Declares output file (will be committed)

### The Command
- `python script.py input.txt output.txt`: Runs the word counting script

## Expected Output

### During Execution

```
[INFO] duct: Starting monitoring for command: datalad run...
[INFO] datalad.run: Submitting /path/to/python script.py input.txt output.txt
[INFO] duct: Sample 1: CPU 25.0%, RSS 45.2 MB
[INFO] duct: Sample 2: CPU 30.5%, RSS 46.1 MB
```

### Duct Summary

```
Summary: Exit Code: 0
Command: datalad run -m "Count words in input file" -i input.txt -o output.txt python script.py input.txt output.txt
Wall Clock Time: 2.345 sec
Memory Peak Usage (RSS): 48.3 MB
Memory Average Usage (RSS): 46.7 MB
Virtual Memory Peak Usage (VSZ): 125.8 MB
Virtual Memory Average Usage (VSZ): 124.2 MB
Memory Peak Percentage: 0.15%
Memory Average Percentage: 0.14%
CPU Peak Usage: 35.2%
Average CPU Usage: 28.7%
```

### DataLad Provenance

```bash
# Check what was recorded
git log --oneline -1
# Output: abc1234 [DATALAD RUNCMD] Count words in input file

# See full run record
git show
# Shows:
# - Commit message
# - Run record JSON with command, inputs, outputs
# - Changes to output.txt (the result)
```

## Verification

```bash
# Check output was created and committed
ls -lh output.txt
cat output.txt
# Output: Word count: 42

# Verify provenance tracking
datalad diff --from HEAD~1
# Shows: input.txt was used, output.txt was created

# View duct logs
ls .duct/logs/
# Files: [timestamp]-[pid]_stdout.log, *_stderr.log, *_usage.jsonl

# Pretty-print resource logs (requires con-duct[all])
con-duct pp .duct/logs/*_usage.jsonl | head -20
```

## Resource Insights

The duct logs reveal:

1. **Python Startup Cost**: ~45 MB memory just to start Python interpreter
2. **Fast Execution**: Simple I/O completes in 2-3 seconds
3. **Low CPU Usage**: ~30% average (most time is I/O and Python startup)
4. **Minimal Memory Growth**: RSS stays relatively flat (no large allocations)
5. **Process Lifecycle**: Can see Python process start, run, exit in samples

This baseline helps you understand:
- Overhead of wrapping commands with `duct datalad run`
- Typical Python execution characteristics
- What "normal" resource usage looks like for comparison with complex tasks

## Variations

### Faster Sampling

```bash
# Take measurements every 0.1 seconds for more detail
duct --sample-interval 0.1 --report-interval 0.5 \
  datalad run -m "Count words (high-resolution monitoring)" \
  -i input.txt -o output.txt \
  python script.py input.txt output.txt
```

### Different Input

```bash
# Create a larger input file
echo "This is a test sentence with many many more words to count in the file." > large_input.txt

# Run with new input
duct --sample-interval 0.5 --report-interval 1 \
  datalad run -m "Count words in large input" \
  -i large_input.txt -o large_output.txt \
  python script.py large_input.txt large_output.txt
```

### Reproducibility Demo

```bash
# Rerun the exact same computation
datalad rerun

# Rerun WITH monitoring (compare resource usage)
duct --sample-interval 0.5 datalad rerun
```

## Key Takeaways

- **Command Pattern**: `duct [opts] datalad run [opts] [command]` is the core pattern used throughout this gallery
- **Layered Tracking**: Duct monitors resources while DataLad tracks provenance - both working together
- **Automatic Commits**: DataLad automatically commits outputs when the command succeeds
- **Run Records**: Complete provenance stored in git history, viewable with `git show`
- **Reproducibility**: `datalad rerun` can re-execute the exact command
- **Resource Baseline**: Even simple tasks have measurable resource footprints

## Next Steps

- Try [Example 02: data-transformation](../02-data-transformation/): Learn about input/output tracking with file transformations
- Modify this example: Try different inputs, change the computation, experiment with duct options
- Read more: [DataLad Run Primer](../../docs/datalad-run-primer.md) for deeper understanding of provenance tracking
- Explore: [Duct Options Reference](../../docs/duct-options.md) for advanced monitoring configuration
