# Data Model: Example Metadata Structure

**Feature**: Duct Gallery - Example Showcase Repository  
**Date**: 2025-01-23  
**Purpose**: Define the structure and metadata for gallery examples

## Overview

This gallery is a documentation project - there's no database or API. The "data model" describes the consistent structure and metadata that each example follows.

## Example Directory Entity

Each example is a self-contained directory following this structure:

### Structure
```
examples/NN-example-name/
├── README.md          # Required: Example documentation
├── script.*           # Required: The script/command to monitor (Python, shell, etc.)
└── [support files]    # Optional: Data files, configs, etc.
```

### Metadata (in README.md frontmatter or first section)

Each example README MUST contain:

| Field | Type | Required | Description | Example |
|-------|------|----------|-------------|---------|
| `name` | String | Yes | Human-readable example name | "Basic Process Monitoring" |
| `category` | String | Yes | Example category | "Basic Usage" |
| `features` | List[String] | Yes | Duct features demonstrated | ["default monitoring", "summary output"] |
| `duration` | String | Yes | Typical execution time | "~5 seconds" or "1-2 minutes ⏱️" |
| `difficulty` | String | Yes | User experience level | "Beginner" / "Intermediate" / "Advanced" |
| `script_type` | String | Yes | Type of example | "Synthetic" / "Real-World" |
| `python_version` | String | Conditional | Required if Python script | "3.10+" |
| `prerequisites` | List[String] | Optional | Special requirements | ["con-duct[all]", "DataLad >= 0.18.0"] |
| `related_examples` | List[String] | Optional | Links to similar examples | ["02-memory-tracking"] |

### README Template Structure

Each example README follows this template:

```markdown
# [Example Number]: [Example Name]

**Category**: [Category Name]  
**Difficulty**: [Beginner/Intermediate/Advanced]  
**Duration**: [Estimated time]  
**Script Type**: [Synthetic/Real-World]

## Overview

[1-2 paragraph description of what this example demonstrates and why it's useful]

## Duct Features Showcased

- [Feature 1]: [Brief explanation]
- [Feature 2]: [Brief explanation]
- [Feature 3]: [Brief explanation]

## Prerequisites

- duct >= 0.8.0 (install: `pip install con-duct`)
- [Any other requirements]

## Quick Start

```bash
# Navigate to this example
cd examples/NN-example-name/

# Run the example
duct [options] [script]
```

## Detailed Explanation

### The Script

[Explain what the monitored script does]

### Duct Command Breakdown

```bash
duct [option1] [option2] script.py [script-args]
```

- `[option1]`: [What it does and why]
- `[option2]`: [What it does and why]
- `script.py`: [Purpose]
- `[script-args]`: [Purpose]

## Expected Output

### During Execution

```
[Sample of what user sees during run]
```

### Summary

```
[Sample of duct summary output]
```

### Log Files

```
[Explanation of generated log files in .duct/logs/]
```

## Variations

### [Optional: Variation 1 Name]

```bash
duct [different options] script.py
```

[Explanation of how this variation differs]

### [Optional: Variation 2 Name]

```bash
duct [different options] script.py --script-option
```

[Explanation]

## Key Takeaways

- [Learning point 1]
- [Learning point 2]
- [Learning point 3]

## Next Steps

- Try [Related Example 1](../NN-example-name/): [Why relevant]
- Try [Related Example 2](../NN-example-name/): [Why relevant]
- Read more: [Link to duct documentation]
```

## Example Categories Entity

Categories organize examples by theme/feature set:

| Category | Description | Example Count | Examples |
|----------|-------------|---------------|----------|
| Basic Usage | Simple process monitoring, getting started | 1 | 01-basic-monitoring |
| Memory Tracking | RSS/VSZ monitoring, memory patterns | 1 | 02-memory-tracking |
| CPU Monitoring | CPU usage tracking | 1 | 03-cpu-monitoring |
| Output Capture | stdout/stderr capture options | 1 | 04-output-capture |
| Custom Formatting | Summary format customization | 1 | 05-custom-formats |
| Sampling/Reporting | Interval configuration, timing | 1 | 06-intervals |
| DataLad Integration | Monitoring DataLad operations | 2 | 07-datalad-clone, 08-datalad-get |
| Complex Scenarios | Multi-process, child tracking | 1 | 09-multiprocess |
| Real-World Applications | Practical use cases | 3 | 10-data-processing, 11-log-analysis, 12-long-running |

## Gallery Index Entity

Main README contains a master table of all examples:

### Index Table Structure

```markdown
| # | Example | Category | Features | Duration | Difficulty |
|---|---------|----------|----------|----------|------------|
| 01 | [Basic Monitoring](examples/01-basic-monitoring/) | Basic Usage | Default monitoring, summary | ~5s | Beginner |
| 02 | [Memory Tracking](examples/02-memory-tracking/) | Memory | RSS/VSZ, peak/avg stats | ~10s | Beginner |
| ... | ... | ... | ... | ... | ... |
```

### Quick Navigation

Categories are linkable sections in main README, providing filtered view:

```markdown
## Examples by Category

### 🎯 Basic Usage
- [01 - Basic Monitoring](examples/01-basic-monitoring/)

### 💾 Memory Tracking
- [02 - Memory Tracking](examples/02-memory-tracking/)

[etc.]
```

## Script Entity

The actual executable files being monitored by duct:

### Python Scripts

**Characteristics**:
- Shebang: `#!/usr/bin/env python3`
- Docstring explaining purpose
- Argument parsing with `argparse` (configurable duration, size, etc.)
- Type hints for clarity
- Main guard: `if __name__ == "__main__":`

**Template**:
```python
#!/usr/bin/env python3
"""
[Script purpose]

This script demonstrates [what it shows about resource usage].
"""
import argparse
import sys
import time

def main(duration: int = 5) -> None:
    """[What the script does]"""
    # Implementation
    pass

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--duration', type=int, default=5,
                        help='Duration in seconds (default: 5)')
    args = parser.parse_args()
    main(args.duration)
```

### Shell Scripts

**Characteristics**:
- Shebang: `#!/bin/bash`
- Comments explaining each step
- POSIX-compliant where possible
- Exit codes for success/failure

**Template**:
```bash
#!/bin/bash
# [Script purpose]
#
# This script demonstrates [what it shows]

set -e  # Exit on error

# [Implementation]
```

## Validation Rules

### Example Completeness

Each example MUST have:
1. ✅ Unique number (01-12)
2. ✅ Descriptive directory name
3. ✅ README.md with all required sections
4. ✅ At least one executable script
5. ✅ All metadata fields populated
6. ✅ Working copy-paste command
7. ✅ Expected output documentation

### Cross-References

1. Main README index MUST list all examples
2. Categories in main README MUST match example metadata
3. Related examples links MUST be bidirectional (if A links to B, B should link to A)
4. All internal links MUST be valid relative paths

### Naming Conventions

1. Directory names: `NN-kebab-case-name` (e.g., `01-basic-monitoring`)
2. Python scripts: `snake_case.py` (e.g., `memory_allocator.py`)
3. Shell scripts: `kebab-case.sh` (e.g., `compress-demo.sh`)
4. Category names: Title Case (e.g., "Basic Usage")
5. Feature tags: Sentence case (e.g., "Default monitoring")

## Relationships

```
Gallery (README.md)
  └─┬─ has many ──> Examples
    │
    ├─ groups by ──> Categories
    │
    └─ links to ──> Resources (duct docs, blog)

Example
  ├─ belongs to ──> Category
  ├─ contains ──> Script(s)
  ├─ contains ──> README.md
  ├─ may have ──> Support Files
  └─ relates to ──> Other Examples

Script
  ├─ is monitored by ──> duct
  ├─ demonstrates ──> Features
  └─ has ──> Execution Characteristics (time, resources)
```

## Example Lifecycle

1. **Creation**: New example added to `examples/NN-name/`
2. **Documentation**: README.md written following template
3. **Testing**: Script verified to run correctly with duct
4. **Integration**: Added to main README index
5. **Cross-Linking**: Related examples updated with bidirectional links
6. **Validation**: Execution time verified, output documented

## Future Extensions

Potential additions (not in initial scope):

- **Tags/Keywords**: Additional metadata for searching
- **Version History**: Track when examples were updated for new duct versions
- **Contributor Info**: Attribution for community-contributed examples
- **Difficulty Rating**: Expand to include time-to-complete estimates
- **Video Walkthroughs**: Links to recorded demonstrations
