# Contributing to Duct + DataLad Run Gallery

Thank you for your interest in contributing! This document provides guidelines for adding new examples to the gallery.

## 📋 Example Requirements

Each example must:

1. **Demonstrate `duct datalad run` integration** - All examples must follow the pattern: `duct [opts] datalad run [opts] [command]`
2. **Be self-contained** - Include all necessary files (scripts, data) within the example directory
3. **Include comprehensive documentation** - Follow the README template (see below)
4. **Be executable** - Must run successfully on Linux/macOS (Windows/WSL acceptable)
5. **Complete in reasonable time** - Most examples < 30 seconds, long-running examples (marked) < 2 minutes
6. **Use Python 3.10+** for computational scripts (or Bash for simple utilities)

## 🗂️ Example Structure

Each example directory should follow this structure:

```
examples/NN-example-name/
├── README.md          # Required: Full documentation
├── script.py          # Required: The computational script (Python or Bash)
├── input-data.*       # Optional: Sample input files if needed
└── config.*           # Optional: Configuration files if needed
```

### Naming Convention

- Directory: `NN-descriptive-name` (e.g., `01-basic-script`, `13-my-example`)
- Scripts: `snake_case.py` for Python, `kebab-case.sh` for Bash
- Number sequentially (use next available number)

## 📝 README Template

Each example README must include these sections:

```markdown
# [Example Number]: [Example Name]

**Category**: [e.g., Data Processing, Analysis, I/O Operations]  
**Difficulty**: [Beginner/Intermediate/Advanced]  
**Duration**: [e.g., ~10 seconds, 1-2 minutes ⏱️]  
**Script Type**: [Synthetic/Real-World]

## Overview

[1-2 paragraphs explaining:
- What computational task this example demonstrates
- Why this pattern is useful
- What makes this interesting from a resource/provenance perspective]

## DataLad Run Concept

[Explain what `datalad run` does in this example:
- What inputs are tracked (-i)
- What outputs are tracked (-o)
- What the run message captures (-m)]

## Duct Monitoring Value

[Explain why monitoring this task is valuable:
- What resource patterns are interesting (memory spikes, CPU usage, I/O)
- What insights duct provides
- How this helps optimize or understand the computation]

## Prerequisites

- duct >= 0.8.0: `pip install con-duct`
- DataLad >= 0.18.0: `pip install datalad`
- Python 3.10+: `python3 --version`
- [Any additional dependencies]

## Setup

```bash
# Navigate to this example
cd examples/NN-example-name/

# Initialize DataLad dataset
datalad create -c text2git .
```

## Running the Example

```bash
# The complete command
duct --sample-interval 0.5 --report-interval 1 \
  datalad run -m "Description of what this does" \
  -i input.txt \
  -o output.txt \
  python script.py input.txt output.txt
```

## Understanding the Command

### Duct Options
- `--sample-interval 0.5`: Take resource measurements every 0.5 seconds
- `--report-interval 1`: Report aggregated stats every 1 second

### DataLad Run Options
- `-m "..."`: Commit message describing this run
- `-i input.txt`: Declare input file (tracked for provenance)
- `-o output.txt`: Declare output file (will be committed)

### The Command
- `python script.py input.txt output.txt`: Your actual computation

## Expected Output

### During Execution

```
[INFO] duct: Starting monitoring...
[DataLad output showing run progress]
[INFO] duct: Resource reports...
```

### Duct Summary

```
Summary: Exit Code: 0
Command: datalad run -m ... python script.py ...
Wall Clock Time: X.XXX sec
Memory Peak Usage (RSS): XX.X MB
Memory Average Usage (RSS): XX.X MB
CPU Peak Usage: XX.X%
```

### DataLad Provenance

```bash
# Check what was recorded
git log --oneline -1
# Output: <hash> [DATALAD RUNCMD] Description of what this does

# See full run record
git show
# Shows: inputs, outputs, command, environment
```

## Verification

```bash
# Check outputs were created
ls -lh output.txt

# Check provenance
datalad diff --from HEAD~1

# View duct logs
ls .duct/logs/
con-duct pp .duct/logs/*_usage.jsonl | head -20
```

## Resource Insights

[Explain what the duct logs reveal:
- Key resource patterns observed
- Bottlenecks or interesting behaviors
- How this helps optimize the task]

## Variations

### [Optional: Variation Name]

```bash
# Different duct options or command parameters
duct [different-opts] datalad run ...
```

[Explain what this variation demonstrates]

## Key Takeaways

- [Learning point 1 about the integration]
- [Learning point 2 about resource patterns]
- [Learning point 3 about provenance tracking]

## Next Steps

- Try [Related Example Name](../NN-example/): [Why it's related]
- Modify this example: [Suggestions for experimentation]
- Read more: [Link to relevant documentation]
```

## 🧪 Testing Your Example

Before submitting, verify:

1. **Clean execution**:
   ```bash
   cd examples/your-example/
   rm -rf .git .datalad .duct  # Clean slate
   datalad create -c text2git .
   # Run your command exactly as documented
   ```

2. **Provenance tracking works**:
   ```bash
   git log --oneline
   git show HEAD
   datalad diff --from HEAD~1
   ```

3. **Duct logs generated**:
   ```bash
   ls .duct/logs/
   # Should see: *_stdout.log, *_stderr.log, *_usage.jsonl
   ```

4. **Execution time acceptable**:
   - Use `time` to verify duration matches documentation
   - Most examples should complete in < 30 seconds

5. **README is complete**:
   - All sections filled out (not placeholders)
   - Code blocks are valid and tested
   - Links work correctly

## 📤 Submission Process

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b add-example-NN-name`
3. **Add your example** following the structure above
4. **Update main README**: Add your example to the Example Index table
5. **Test thoroughly** using the checklist above
6. **Commit with clear message**: `docs: add example NN - descriptive name`
7. **Submit a Pull Request** with description:
   - What computational pattern it demonstrates
   - What makes it interesting
   - Any special requirements

## 💡 Example Ideas

We're especially interested in examples demonstrating:

- Scientific computing workflows (genomics, imaging, simulations)
- Data processing pipelines
- Machine learning training/inference
- Document processing
- Numerical computations
- Network/distributed tasks
- Resource-constrained scenarios

## ❓ Questions?

- Open an issue for discussion before starting large examples
- Check existing examples for patterns and conventions
- Ask in pull request if unsure about approach

## 📜 Code of Conduct

Be respectful and constructive. This is an educational resource - focus on clear teaching and practical value.

Thank you for contributing!
