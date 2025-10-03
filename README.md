# Duct + DataLad Run Gallery

A comprehensive gallery of examples showcasing the integration of **duct** (resource monitoring) with **DataLad run** (provenance tracking) for reproducible, monitored computational workflows.

## 🎯 Project Overview

This gallery demonstrates how combining [duct](https://github.com/con/duct) with [DataLad](https://www.datalad.org/)'s `datalad run` command provides both:

- **Resource Insights** (via duct): Track CPU usage, memory consumption, I/O patterns, and execution time
- **Provenance Tracking** (via DataLad): Automatic recording of inputs, outputs, commands, and computational lineage

Together, these tools give you complete visibility into your computational workflows - what resources they consumed AND how to reproduce them exactly.

### Why This Combination Matters

Scientific computing workflows benefit from:
1. **Understanding resource requirements** for planning and optimization
2. **Ensuring reproducibility** for validation and sharing
3. **Tracking computational history** for attribution and debugging

This gallery shows you how to achieve all three with a simple command pattern: `duct datalad run [your-command]`

## 📦 Installation

See [docs/installation.md](docs/installation.md) for complete installation instructions.

**Quick install**:
```bash
# Install duct
pip install con-duct

# Install DataLad (requires git-annex)
pip install datalad

# Verify installations
duct --version
datalad --version
```

## 🚀 Quick Start

Try your first `duct datalad run` example in under 60 seconds:

```bash
# Clone this gallery
git clone <repository-url>
cd con-duct-gallary

# Navigate to the first example
cd examples/01-basic-script

# Initialize a DataLad dataset
datalad create -c text2git .

# Run the example with monitoring
duct --sample-interval 0.5 --report-interval 1 \
  datalad run -m "Basic computation example" \
  -i input.txt -o output.txt \
  python script.py input.txt output.txt

# Check the results
cat output.txt                    # See computation results
git log --oneline                 # See DataLad provenance
ls .duct/logs/                    # See duct resource logs
```

See [Example 01: basic-script](examples/01-basic-script/) for detailed explanation.

## 📚 Example Index

| # | Example | Computational Pattern | Duct Focus | DataLad Focus | Duration | Difficulty |
|---|---------|----------------------|------------|---------------|----------|------------|
| 01 | [basic-script](examples/01-basic-script/) | Simple Python computation | Basic monitoring | Simple run command | ~5s | Beginner |
| 02 | [data-transformation](examples/02-data-transformation/) | File transformation | I/O tracking | Input/output specification | ~10s | Beginner |
| 03 | [image-processing](examples/03-image-processing/) | Image operations | Memory usage patterns | Multiple inputs | ~15s | Intermediate |
| 04 | [analysis-workflow](examples/04-analysis-workflow/) | Data analysis | CPU patterns | Message annotation | ~10s | Intermediate |
| 05 | [memory-intensive](examples/05-memory-intensive/) | Large computations | Peak memory tracking | Resource tracking | ~10s | Intermediate |
| 06 | [io-heavy](examples/06-io-heavy/) | File processing | I/O bandwidth | File handling | ~15s | Intermediate |
| 07 | [batch-processing](examples/07-batch-processing/) | Multiple files | Batch efficiency | Iteration patterns | ~20s | Intermediate |
| 08 | [parallel-tasks](examples/08-parallel-tasks/) | Parallel execution | Multi-core usage | Parallel runs | ~15s | Advanced |
| 09 | [long-computation](examples/09-long-computation/) | Extended tasks | Time tracking | Long-running provenance | 1-2min | Intermediate |
| 10 | [pipeline-step](examples/10-pipeline-step/) | Workflow component | Pipeline overhead | Chaining runs | ~10s | Advanced |
| 11 | [custom-output](examples/11-custom-output/) | Custom reporting | Output formats | Custom summaries | ~5s | Intermediate |
| 12 | [rerun-demo](examples/12-rerun-demo/) | Reproducibility demo | Comparison runs | datalad rerun feature | ~10s | Intermediate |

## 🔍 Understanding the Integration

### The Command Pattern

Every example follows this three-layer structure:

```
duct [duct-options] datalad run [run-options] [command]
 │         │            │            │             │
 │         │            │            │             └─ Your actual computation
 │         │            │            └─ DataLad tracking options (-i, -o, -m)
 │         │            └─ Provenance command
 │         └─ Resource monitoring options
 └─ Monitoring wrapper
```

**Layer 1 - duct**: Wraps everything to monitor resource usage
**Layer 2 - datalad run**: Wraps your command to track provenance
**Layer 3 - command**: Your actual computational task

### What You Get

After running `duct datalad run [command]`:

1. **Duct Summary** (terminal output):
   - Exit code
   - Wall clock time
   - Peak and average memory (RSS, VSZ)
   - CPU usage statistics

2. **Duct Logs** (`.duct/logs/`):
   - JSON lines format with detailed resource samples
   - Timestamp for each measurement
   - Process tree tracking

3. **DataLad Run Record** (git history):
   - Commit with your message
   - Tracked inputs and outputs
   - Exact command that was run
   - Environment information

4. **Reproducibility**:
   - `datalad rerun` to re-execute with identical command
   - `duct datalad rerun` to re-execute WITH monitoring

## 🎓 Learning Path

**New to both tools?** Start here:
1. Read [docs/installation.md](docs/installation.md)
2. Try [Example 01: basic-script](examples/01-basic-script/)
3. Read [docs/datalad-run-primer.md](docs/datalad-run-primer.md)
4. Read [docs/duct-options.md](docs/duct-options.md)
5. Explore examples by computational pattern

**Focus on resource monitoring?**
- [Example 05: memory-intensive](examples/05-memory-intensive/)
- [Example 06: io-heavy](examples/06-io-heavy/)
- [Example 08: parallel-tasks](examples/08-parallel-tasks/)

**Focus on provenance?**
- [Example 02: data-transformation](examples/02-data-transformation/)
- [Example 10: pipeline-step](examples/10-pipeline-step/)
- [Example 12: rerun-demo](examples/12-rerun-demo/)

**Building workflows?**
- [Example 04: analysis-workflow](examples/04-analysis-workflow/)
- [Example 07: batch-processing](examples/07-batch-processing/)
- [Example 10: pipeline-step](examples/10-pipeline-step/)

## 🤝 Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on adding new examples.

## 📖 Resources

### Duct Documentation
- [Duct GitHub Repository](https://github.com/con/duct)
- [Duct PyPI Package](https://pypi.org/project/con-duct/)
- [Duct Blog Post](https://blog.datalad.org/posts/intro-duct-tion/)

### DataLad Documentation
- [DataLad Handbook](http://handbook.datalad.org/)
- [DataLad Documentation](https://docs.datalad.org/)
- [DataLad GitHub](https://github.com/datalad/datalad)
- [datalad run Tutorial](http://handbook.datalad.org/en/latest/basics/basics-run.html)

### Additional Resources
- [git-annex Documentation](https://git-annex.branchable.com/)
- [Troubleshooting Guide](docs/troubleshooting.md)

## 📄 License

This gallery repository is provided for educational purposes. Individual tools (duct, DataLad) have their own licenses - see their respective repositories.

## 🙏 Acknowledgments

- **duct** by the [Center for Open Neuroscience (CON)](https://github.com/con)
- **DataLad** by the [DataLad Team](https://www.datalad.org/about.html)
