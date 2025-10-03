# Research: Duct + DataLad Run Gallery Technical Decisions

**Feature**: Duct Gallery - Example Showcase Repository  
**Date**: 2025-01-23 (Updated with DataLad run focus)  
**Purpose**: Document technical decisions for gallery showcasing `duct datalad run` integration

## Core Concept Decision

**Decision**: Gallery showcases `duct` wrapping `datalad run` commands exclusively

**Rationale**:
- **Combined Value**: Demonstrates integration of two powerful tools - resource monitoring (duct) + provenance tracking (DataLad)
- **Real Workflow**: Reflects actual scientific computing workflows where both monitoring and reproducibility matter
- **Unique Positioning**: Shows duct's value in DataLad ecosystem, not generic process monitoring
- **Command Pattern**: All examples follow: `duct [duct-opts] datalad run [run-opts] [command]`

**What This Means**:
- Every example includes a DataLad dataset (created or used)
- Every example demonstrates `datalad run` for provenance
- Duct monitors the run command, tracking resources
- Results are both reproducible (DataLad) and measured (duct)

**Alternatives Considered**:
- **Generic duct examples** - Rejected: Doesn't showcase DataLad integration
- **DataLad-only examples** - Rejected: Misses the duct value proposition
- **Mix of duct-only and duct+datalad** - Rejected: Unfocused, user specified datalad run focus

## Example Script Language Decision

**Decision**: Python 3.10+ for computational scripts, Bash for simple utilities

**Rationale**:
- **Python 3.10+**: 
  - Standard in scientific computing
  - Rich ecosystem for data processing (numpy, pandas, etc. when needed)
  - Clean syntax for teaching
  - Compatible with DataLad Python API (if needed)
- **Bash**:
  - Simple file operations, batch processing
  - Demonstrates shell command monitoring

**Alternatives Considered**:
- **R scripts** - Deferred: Could add later, Python more universal
- **Julia** - Rejected: Additional dependency, smaller user base
- **Compiled languages** - Rejected: Build complexity

## DataLad Dataset Structure Decision

**Decision**: Each example directory can be initialized as a DataLad dataset, or use a minimal test dataset

**Rationale**:
- **Flexibility**: Simple examples create dataset on-the-fly, complex ones may use pre-existing structure
- **Reproducibility**: Users can re-run examples from scratch
- **Lightweight**: No large annexed files unless demonstrating specific I/O patterns
- **Self-Contained**: Example directory contains everything needed

**Implementation Pattern**:
```bash
# In example directory
datalad create -c text2git .  # Initialize if needed
duct datalad run -m "Description" [command]
```

**Alternatives Considered**:
- **One big dataset** - Rejected: Coupling between examples
- **Submodules** - Rejected: Complexity for users
- **No real datasets** - Rejected: Can't demonstrate datalad run properly

## Documentation Format Decision

**Decision**: Markdown READMEs with consistent template, focus on `duct datalad run` integration

**Template Sections**:
1. Overview (what computational task this demonstrates)
2. DataLad Run Concept (what datalad run does here)
3. Duct Monitoring Value (why monitor this particular task)
4. Prerequisites
5. Setup (initialize dataset if needed)
6. Command (the actual `duct datalad run` invocation)
7. Understanding the Command (break down duct options + datalad run options)
8. Expected Output (both duct summary and DataLad run-record)
9. Verification (check provenance with `datalad diff`, `git log`)
10. Resource Insights (what the duct logs reveal)
11. Variations (other duct options to try)
12. Next Steps

**Rationale**: Users need to understand both tools and their interaction

**Alternatives Considered**:
- **Separate duct/DataLad sections** - Rejected: Artificial separation
- **Jupyter Notebooks** - Rejected: Harder to version control provenance

## Example Execution Time Strategy

**Decision**: Design examples to complete quickly by default, with optional duration parameters

**Rationale**:
- **Quick Validation**: Users can verify setup works in <30 seconds (most examples)
- **CI/CD Friendly**: Fast execution enables automated testing
- **Configurable**: Script accepts `--duration` argument for longer demos
- **Clear Marking**: Long-running examples clearly state "Estimated: 1-2 minutes"

**Implementation**:
```python
# Example pattern for scripts
import argparse
parser = argparse.ArgumentParser()
parser.add_argument('--duration', type=int, default=5, 
                    help='Duration in seconds (default: 5)')
```

**Alternatives Considered**:
- **All examples < 10 seconds** - Rejected: Can't demonstrate long-running monitoring effectively
- **No time limits** - Rejected: Poor user experience, CI unfriendly
- **Separate quick/long directories** - Rejected: Artificial division

## Duct Version Compatibility Decision

**Decision**: Target duct >= 0.8.0, document in README

**Rationale**:
- **Current Stable**: Recent stable release with all major features
- **Backward Compatible**: Most features work on older versions
- **Version Markers**: Note if specific example requires newer features

**Documentation**:
- Main README includes minimum duct version
- Individual examples note if they need specific version
- Installation guide shows version check: `duct --version`

**Alternatives Considered**:
- **Latest only** - Rejected: Excludes users on stable/LTS versions
- **Multiple version examples** - Rejected: Maintenance burden, confusing

## Command Pattern Decision

**Decision**: All examples use the pattern `duct [duct-opts] datalad run [run-opts] [command]`

**Rationale**:
- **Consistency**: Users learn one pattern that applies everywhere
- **Layered Understanding**: Duct wraps datalad run, which wraps the actual command
- **Clear Separation**: Duct options vs DataLad run options vs command arguments

**Example Command Structure**:
```bash
duct \
  --sample-interval 0.5 \
  --report-interval 2 \
  --output-prefix results/duct- \
  datalad run \
  -m "Process data file" \
  -i input.txt \
  -o output.txt \
  python script.py input.txt output.txt
```

**Teaching Points**:
- Duct options control monitoring behavior
- DataLad run options control provenance (inputs, outputs, message)
- Command is what actually does the work
- Both tools' logs are preserved

**Alternatives Considered**:
- **duct only** - Rejected: No provenance tracking
- **datalad run only** - Rejected: No resource monitoring  
- **Separate commands** - Rejected: Doesn't showcase integration

## Example Categories & Coverage

**Decision**: 12 examples covering different computational patterns with `duct datalad run`

| # | Example | Computational Pattern | Duct Focus | DataLad Focus |
|---|---------|----------------------|------------|---------------|
| 01 | basic-script | Simple Python computation | Basic monitoring | Simple run command |
| 02 | data-transformation | File transformation | I/O tracking | Input/output specification |
| 03 | image-processing | Image operations | Memory usage | Multiple inputs |
| 04 | analysis-workflow | Data analysis | CPU patterns | Message annotation |
| 05 | memory-intensive | Large computations | Peak memory | Resource tracking |
| 06 | io-heavy | File processing | I/O bandwidth | File handling |
| 07 | batch-processing | Multiple files | Batch efficiency | Iteration patterns |
| 08 | parallel-tasks | Parallel execution | Multi-core usage | Parallel runs |
| 09 | long-computation | Extended tasks | Time tracking | Long-running provenance |
| 10 | pipeline-step | Workflow component | Pipeline overhead | Chaining runs |
| 11 | custom-output | Custom reporting | Output formats | Custom summaries |
| 12 | rerun-demo | Reproducibility | Comparison runs | datalad rerun feature |

**Rationale**: Covers common scientific computing patterns while demonstrating both tools' capabilities

**Key Insights Each Example Provides**:
- **Provenance**: What DataLad tracks automatically
- **Resources**: What duct reveals about execution
- **Combined Value**: How both together improve workflow understanding

## Platform Independence Strategy

**Decision**: POSIX-compliant, focus on Linux/macOS, WSL for Windows

**Rationale**:
- **DataLad Requirement**: DataLad works best on Unix-like systems
- **git-annex**: Core DataLad dependency, best supported on Linux/macOS
- **Duct**: Cross-platform Python, but targets Unix process model

**Platform Guidance**:
- Primary: Linux, macOS
- Windows: WSL2 recommended (full git-annex support)
- Document platform requirements clearly

**Alternatives Considered**:
- **Windows native** - Deferred: git-annex limitations on Windows
- **Docker only** - Rejected: Adds complexity, most users have native Unix

## Dependency Management Decision

**Decision**: duct and DataLad are required for all examples; Python stdlib for most scripts

**Rationale**:
- **Core Dependencies**: Both duct and DataLad are essential - this is a gallery showcasing their integration
- **Installation Guide**: Comprehensive docs/installation.md covers both tools
- **Version Requirements**:
  - duct >= 0.8.0
  - DataLad >= 0.18.0
  - Python >= 3.10
  - git-annex (DataLad dependency)

**Optional Dependencies**:
- con-duct[all] for log analysis examples (if included)
- Domain-specific packages (numpy, etc.) only in examples that need them, with clear docs

**Alternatives Considered**:
- **Make DataLad optional** - Rejected: Defeats the purpose of this focused gallery
- **Require many packages** - Rejected: Keep examples lightweight where possible

## README Structure Decision

**Decision**: Comprehensive main README emphasizing `duct datalad run` integration

**Sections**:
1. **Project Overview**: Gallery purpose, duct+DataLad value proposition
2. **Installation**: Both duct and DataLad setup
3. **Quick Start**: Run your first `duct datalad run` in 60 seconds
4. **Understanding the Integration**: How duct and DataLad complement each other
5. **Example Index**: Table with all examples, computational patterns, focus areas
6. **Command Pattern**: Anatomy of `duct datalad run` command
7. **Usage Tips**: Common duct options, DataLad run patterns
8. **Interpreting Results**: Reading duct logs + DataLad provenance
9. **Contributing**: How to add examples
10. **Resources**: Links to duct docs, DataLad docs, blog posts

**Rationale**: Users need context on why these tools work well together

**Alternatives Considered**:
- **Tool-centric organization** - Rejected: Misses the integration story
- **Separate intro docs** - Rejected: Entry barrier, prefer single README

## Next Steps

Research complete. Proceeding to Phase 1: Design & Contracts
- Create data-model.md (example metadata structure)
- Create quickstart.md (validation scenarios)
- Update agent context file
