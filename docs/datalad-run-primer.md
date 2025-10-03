# DataLad Run Primer

A quick introduction to `datalad run` and how it tracks computational provenance.

## What is `datalad run`?

`datalad run` is a DataLad command that:

1. **Executes your command** (script, program, pipeline step)
2. **Tracks what happened** (inputs, outputs, exact command)
3. **Records everything in git** (commit with full provenance)
4. **Enables reproduction** (can re-run exactly via `datalad rerun`)

It's like a super-powered shell command that remembers everything.

## Why Use It?

Traditional approach:
```bash
python analyze.py data.csv results.txt
# Results created, but:
# - What exact command was run?
# - What version of data.csv?
# - When was this done?
# - Can I reproduce this?
```

With `datalad run`:
```bash
datalad run -m "Analyze data" \
  -i data.csv -o results.txt \
  python analyze.py data.csv results.txt
# Now you have:
# ✓ Exact command recorded
# ✓ Input version tracked
# ✓ Output committed
# ✓ Full reproducibility
```

## Basic Syntax

```bash
datalad run [OPTIONS] [COMMAND]
```

**Essential options**:
- `-m "message"`: Describe what this run does (required for commit message)
- `-i file`: Declare input file(s) - tracked for changes
- `-o file`: Declare output file(s) - will be committed
- `--explicit`: Only track explicitly declared inputs/outputs (recommended)

## Example: Simple Computation

```bash
# Setup
datalad create -c text2git my-analysis
cd my-analysis
echo "1,2,3,4,5" > numbers.txt

# Run with provenance
datalad run -m "Sum the numbers" \
  -i numbers.txt \
  -o sum.txt \
  python -c "print(sum(map(int, open('numbers.txt').read().split(','))))" > sum.txt

# What happened?
git log --oneline
# Shows: [DATALAD RUNCMD] Sum the numbers

git show HEAD
# Shows full run record with:
# - Command that was run
# - Input files (numbers.txt)
# - Output files (sum.txt)
# - Timestamp and environment info
```

## Input/Output Specification

### Inputs (`-i`)

Declare files that your command **reads**:

```bash
datalad run -m "Process data" \
  -i raw_data.csv \
  -i config.json \
  python process.py
```

**Why declare inputs?**
- DataLad tracks their state (version, checksum)
- If inputs change, you know results may differ
- Enables dependency tracking

### Outputs (`-o`)

Declare files that your command **creates or modifies**:

```bash
datalad run -m "Generate plots" \
  -o plot1.png \
  -o plot2.png \
  python make_plots.py
```

**Why declare outputs?**
- Automatically committed after command succeeds
- Tracked changes to outputs
- Clear record of what was generated

### Wildcards

Use glob patterns for multiple files:

```bash
datalad run -m "Process batch" \
  -i 'inputs/*.txt' \
  -o 'outputs/*.csv' \
  bash process_all.sh
```

## Message Annotation

The `-m "message"` is your commit message. Make it descriptive:

**Good messages**:
- `"Extract features from MRI scans using method X"`
- `"Transform data: normalize and filter outliers"`
- `"Train model on dataset v2.1 with hyperparams from config.json"`

**Poor messages**:
- `"Run script"`
- `"Analysis"`
- `"Try new thing"`

## The Run Record

After `datalad run`, inspect the record:

```bash
# View the commit
git show HEAD

# Example output:
commit abc123...
Author: You <you@example.com>
Date:   ...

    [DATALAD RUNCMD] Your message
    
    === Do not change lines below ===
    {
     "chain": [],
     "cmd": "python script.py input.txt output.txt",
     "dsid": "...",
     "exit": 0,
     "inputs": ["input.txt"],
     "outputs": ["output.txt"],
     "pwd": "."
    }
    ^^^ Do not change lines above ^^^
```

This JSON block contains everything needed to reproduce the run.

## Reproducibility with `datalad rerun`

Re-execute a recorded run:

```bash
# Rerun the most recent run
datalad rerun

# Rerun a specific commit
datalad rerun abc123

# Rerun with modifications
datalad rerun --since HEAD~5  # Rerun last 5 runs
```

**Combined with duct**:
```bash
# Original run
duct datalad run -m "Analysis" python analyze.py

# Reproduce with monitoring
duct datalad rerun
```

## Workflow Patterns

### Sequential Steps

```bash
# Step 1: Data cleaning
datalad run -m "Clean data" \
  -i raw.csv -o clean.csv \
  python clean.py raw.csv clean.csv

# Step 2: Analysis (uses output from step 1)
datalad run -m "Analyze" \
  -i clean.csv -o results.txt \
  python analyze.py clean.csv results.txt
```

Each step records its provenance. The chain is visible in git history.

### Iteration and Refinement

```bash
# First attempt
datalad run -m "Try method A" \
  -i data.csv -o results_a.txt \
  python method_a.py

# Different approach (keeping both results)
datalad run -m "Try method B" \
  -i data.csv -o results_b.txt \
  python method_b.py

# Now you have both results + provenance for each
```

### Configuration Tracking

```bash
# Include config in inputs
datalad run -m "Train model with config v3" \
  -i training_data.csv \
  -i config_v3.json \
  -o model.pkl \
  python train.py --config config_v3.json
```

## Common Patterns

### No outputs (side effects)

```bash
datalad run -m "Send results to database" \
  -i results.csv \
  python upload.py results.csv
# Still records what was done, even without file outputs
```

### Modifying in-place

```bash
datalad run -m "Update data file" \
  -i data.csv -o data.csv \
  python modify_inplace.py data.csv
# Same file as input and output = tracked modification
```

### External commands

```bash
datalad run -m "Compress images" \
  -i 'images/*.png' \
  -o 'compressed/*.jpg' \
  bash -c 'for f in images/*.png; do convert $f compressed/$(basename $f .png).jpg; done'
```

## Best Practices

1. **Always use `-m`**: Descriptive messages help future you
2. **Declare all inputs**: Better to over-specify than miss dependencies
3. **Declare outputs explicitly**: Use `--explicit` to avoid auto-detection surprises
4. **Test before running**: Verify command works manually first
5. **Check the record**: Use `git show HEAD` to verify tracking
6. **Use relative paths**: Makes datasets portable
7. **Keep runs focused**: One logical step per run (easier to understand and rerun)

## Differences from Regular Commands

| Regular Shell | `datalad run` |
|--------------|---------------|
| `python script.py` | `datalad run -m "..." python script.py` |
| No record | Full provenance in git |
| Manual commits | Auto-commit outputs |
| Manual tracking | Automatic input/output tracking |
| "What did I do?" | Exact command recorded |
| Reproduction: guesswork | Reproduction: `datalad rerun` |

## Integration with duct

When combined with duct, you get both provenance AND resource insights:

```bash
duct --sample-interval 0.5 --report-interval 2 \
  datalad run -m "Analyze dataset" \
  -i data.csv -o results.txt \
  python analyze.py data.csv results.txt
```

You get:
- **From DataLad**: What was done, when, with what inputs
- **From duct**: How much memory, CPU, time it took

Perfect for:
- Understanding computational costs
- Optimizing workflows
- Planning resource allocation
- Ensuring reproducibility

## Troubleshooting

### Outputs not committed

- Check that files were actually created
- Ensure `-o` paths match actual output locations
- Use `git status` to see what's uncommitted

### "Nothing to save"

- Command might have failed (check exit code)
- Outputs might be identical to existing files
- Check that output files are in tracked paths

### Permission errors

- Ensure write permissions for output directories
- Check that DataLad dataset is initialized (`datalad create`)

## Further Reading

- [DataLad Handbook: Run Chapter](http://handbook.datalad.org/en/latest/basics/basics-run.html)
- [DataLad Run Documentation](https://docs.datalad.org/en/stable/generated/man/datalad-run.html)
- [DataLad Rerun Documentation](https://docs.datalad.org/en/stable/generated/man/datalad-rerun.html)

## Next Steps

- Try [Example 01: basic-script](../examples/01-basic-script/) to see `datalad run` in action
- Read [Duct Options Reference](duct-options.md) to understand monitoring
- Explore [Example 12: rerun-demo](../examples/12-rerun-demo/) for reproducibility patterns
