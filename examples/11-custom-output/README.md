# Example 11: Custom Output Formats

**Category**: Custom Reporting  
**Difficulty**: Intermediate  
**Duration**: ~5 seconds  
**Script Type**: Synthetic

## Overview

Demonstrates duct's `--summary-format` option for customizing resource report output. Shows how to create concise summaries, CSV output, or custom formatting.

## DataLad Run Concept

Standard provenance tracking - the focus here is on duct's reporting flexibility.

## Duct Monitoring Value

Custom output formats enable:
- **Automation**: Parse duct output in scripts
- **Logging**: Structured output for logs
- **Reporting**: Custom summaries for stakeholders
- **Integration**: Feed results into monitoring systems

## Prerequisites

- duct >= 0.8.0, DataLad >= 0.18.0, Python 3.10+

## Setup

```bash
cd examples/11-custom-output/
datalad create -c text2git .
```

## Running the Example

### Default Summary
```bash
duct datalad run -m "Task with default summary" \
  python task.py
```

### Concise Summary
```bash
duct --summary-format "Time: {wall_clock_time:.2f}s | Peak Memory: {peak_rss!S}" \
  datalad run -m "Task with concise summary" \
  python task.py
```

### CSV Format
```bash
duct --summary-format "{wall_clock_time},{peak_rss},{average_pcpu}" \
  datalad run -m "Task with CSV summary" \
  python task.py
```

### Custom Template
```bash
duct --summary-format "Exit: {exit_code!E}\\nDuration: {wall_clock_time:.3f}s\\nMemory: {peak_rss!S} peak, {average_rss!S} avg\\nCPU: {average_pcpu:.1f}% avg" \
  datalad run -m "Task with custom template" \
  python task.py
```

## Key Takeaways

- Flexible output formatting
- Machine-readable formats (CSV, JSON-like)
- Custom summaries for different use cases
- Integration with external tools

## Next Steps

- Read [Duct Options Reference](../../docs/duct-options.md) for all format variables
- Create custom formats for your workflow
