# Duct Options Reference

A comprehensive guide to duct command-line options for resource monitoring.

## Basic Usage

```bash
duct [OPTIONS] COMMAND [COMMAND_ARGS...]
```

Duct wraps your command and monitors its resource usage. All options come before the command.

## Core Monitoring Options

### `--sample-interval` / `-si`

**Description**: How often to measure resource usage (in seconds).

**Default**: 1.0 second

**Usage**:
```bash
duct --sample-interval 0.5 python script.py
```

**When to use**:
- **Short tasks (< 10s)**: Use 0.1-0.5 for detailed tracking
- **Medium tasks (10-60s)**: Use 0.5-1.0 for good balance
- **Long tasks (> 60s)**: Use 1.0-2.0 to reduce overhead

**Trade-offs**:
- Smaller interval = more accurate, more overhead
- Larger interval = less accurate, less overhead

**Example**:
```bash
# High precision for 5-second task
duct --sample-interval 0.2 python quick_task.py

# Standard precision for normal task
duct --sample-interval 1.0 python normal_task.py

# Low overhead for long task
duct --sample-interval 2.0 python long_task.py
```

### `--report-interval` / `-ri`

**Description**: How often to report aggregated statistics during execution (in seconds).

**Default**: 60.0 seconds

**Usage**:
```bash
duct --report-interval 5 python script.py
```

**Important**: Must be >= sample-interval

**When to use**:
- **Short tasks**: Set to task duration or disable reporting
- **Long tasks**: Set to 5-30s for periodic updates
- **Interactive monitoring**: Smaller values for real-time feedback

**Example**:
```bash
# Report every 2 seconds for interactive monitoring
duct --sample-interval 0.5 --report-interval 2 python task.py

# Report every 30 seconds for long job
duct --sample-interval 1 --report-interval 30 python long_job.py
```

**Output**:
```
[2025-01-23 10:30:00] INFO: Samples: 10, Avg CPU: 45.2%, Avg RSS: 125.3 MB
[2025-01-23 10:30:05] INFO: Samples: 20, Avg CPU: 48.1%, Avg RSS: 130.1 MB
```

## Output Control Options

### `--output-prefix` / `-p`

**Description**: Prefix for log files. Supports variables: `{datetime}`, `{datetime_filesafe}`, `{pid}`.

**Default**: `.duct/logs/{datetime_filesafe}-{pid}_`

**Usage**:
```bash
duct --output-prefix results/run- python script.py
```

**Examples**:
```bash
# Custom directory
duct --output-prefix experiments/trial1- python experiment.py
# Creates: experiments/trial1-stdout.log, experiments/trial1-stderr.log, etc.

# With datetime
duct --output-prefix "runs/{datetime_filesafe}_" python task.py
# Creates: runs/2025-01-23T10-30-00_stdout.log, etc.

# With process ID
duct --output-prefix "logs/{pid}_" python task.py
# Creates: logs/12345_stdout.log, etc.
```

**Directory creation**: Leading directories are created automatically.

### `--capture-outputs` / `-c`

**Description**: Which output streams to capture to files.

**Options**: `all`, `none`, `stdout`, `stderr`

**Default**: `all`

**Usage**:
```bash
duct --capture-outputs stdout python script.py
```

**Examples**:
```bash
# Capture everything (default)
duct --capture-outputs all python script.py

# Don't capture (see output in terminal)
duct --capture-outputs none python script.py

# Only capture errors
duct --capture-outputs stderr python script.py
```

**Use cases**:
- `all`: Preserve all output for later review
- `none`: Interactive scripts, real-time monitoring
- `stdout`: Keep results, see errors immediately
- `stderr`: Keep errors, see results immediately

### `--outputs` / `-o`

**Description**: Which streams to print to terminal during execution.

**Options**: `all`, `none`, `stdout`, `stderr`

**Default**: `all`

**Usage**:
```bash
duct --outputs none python script.py
```

**Combined with capture**:
```bash
# Capture all, but show nothing (quiet mode)
duct --capture-outputs all --outputs none python script.py

# Capture nothing, show everything (terminal-only mode)
duct --capture-outputs none --outputs all python script.py

# Capture all, show only errors
duct --capture-outputs all --outputs stderr python script.py
```

### `--summary-format`

**Description**: Template for the final summary output.

**Default**: Multi-line summary with all statistics

**Usage**:
```bash
duct --summary-format "Exit: {exit_code}, Time: {wall_clock_time:.2f}s" python script.py
```

**Available variables**:
- `{exit_code}`: Command exit code
- `{command}`: Full command that was run
- `{wall_clock_time}`: Total execution time in seconds
- `{peak_rss}`: Peak memory (RSS) in bytes
- `{average_rss}`: Average memory (RSS) in bytes
- `{peak_vsz}`: Peak virtual memory in bytes
- `{average_vsz}`: Average virtual memory in bytes
- `{peak_pmem}`: Peak memory percentage
- `{average_pmem}`: Average memory percentage
- `{peak_pcpu}`: Peak CPU percentage
- `{average_pcpu}`: Average CPU percentage
- `{logs_prefix}`: Path to log files

**Format specifiers**:
- `!S`: Human-readable file size (colored)
- `!E`: Colored exit code (green=0, red=other)
- `!N`: Colored if not None
- `!X`: Colored by truthiness

**Examples**:
```bash
# Minimal summary
duct --summary-format "Time: {wall_clock_time:.2f}s, Peak Memory: {peak_rss!S}" python task.py

# CSV-friendly
duct --summary-format "{wall_clock_time},{peak_rss},{average_pcpu}" python task.py

# Verbose
duct --summary-format "Command: {command}\nTime: {wall_clock_time:.3f}s\nMemory Peak: {peak_rss!S}\nCPU Avg: {average_pcpu:.1f}%" python task.py
```

### `--colors`

**Description**: Enable colored output in summary.

**Default**: False (no colors)

**Usage**:
```bash
duct --colors python script.py
```

**Effects**:
- Exit code: Green if 0, red otherwise
- Memory stats: Green if measured, red if None
- Makes output easier to read but may not work in all terminals

### `--clobber`

**Description**: Overwrite existing log files.

**Default**: False (error if logs exist)

**Usage**:
```bash
duct --clobber python script.py
```

**Use case**: Re-running with same output prefix.

## Behavior Options

### `--fail-time` / `-ft`

**Description**: Minimum runtime (seconds) before keeping logs for failed commands.

**Default**: 3.0 seconds

**Usage**:
```bash
duct --fail-time 10 python script.py
```

**Behavior**:
- If command fails AND runtime < fail-time: Delete logs
- If command fails AND runtime >= fail-time: Keep logs
- If command succeeds: Always keep logs

**Values**:
- `0`: Keep logs for all failures (regardless of runtime)
- `-1`: Never keep logs for failures
- `> 0`: Keep logs for failures that ran at least this long

**Rationale**: Quick failures are often trivial errors (typos, missing files). Long failures are worth investigating.

**Examples**:
```bash
# Always keep failure logs
duct --fail-time 0 python task.py

# Never keep failure logs
duct --fail-time -1 python task.py

# Keep if failed after running 5+ seconds
duct --fail-time 5 python task.py
```

### `--mode`

**Description**: Session mode for process tracking.

**Options**: `new-session` (default), `current-session`

**Default**: `new-session`

**Usage**:
```bash
duct --mode current-session python script.py
```

**Modes**:
- `new-session`: Start command in new session (isolates process tree)
- `current-session`: Track current session (useful for SLURM jobs, containers)

**When to use current-session**:
- Monitoring SLURM job allocations
- Containerized environments
- When you want to track the parent session

### `--record-types` / `-t`

**Description**: What types of information to record in logs.

**Options**: `all`, `system-summary`, `processes-samples`

**Default**: `all`

**Usage**:
```bash
duct --record-types processes-samples python script.py
```

**Types**:
- `system-summary`: System information (OS, CPU, memory)
- `processes-samples`: Resource samples over time
- `all`: Both

### `--message` / `-m`

**Description**: Descriptive message about this execution (recorded in logs).

**Default**: Empty string

**Usage**:
```bash
duct --message "Experiment 5: testing hypothesis X" python experiment.py
```

**Stored in**: Log files metadata

**Use case**: Labeling runs for later analysis.

### `--log-level` / `-l`

**Description**: Logging verbosity to stderr.

**Options**: `NONE`, `CRITICAL`, `ERROR`, `WARNING`, `INFO`, `DEBUG`

**Default**: `INFO`

**Usage**:
```bash
duct --log-level DEBUG python script.py
```

**Levels**:
- `NONE`: No duct output at all
- `CRITICAL`: Only critical errors
- `ERROR`: Errors
- `WARNING`: Warnings and errors
- `INFO`: Normal operation messages
- `DEBUG`: Detailed debugging info

### `--quiet` / `-q`

**Description**: Deprecated. Use `--log-level NONE` instead.

## Common Combinations

### Quick Interactive Task

```bash
duct --sample-interval 0.5 --report-interval 1 --outputs all python task.py
```

### Long Background Job

```bash
duct --sample-interval 2 --report-interval 30 --outputs none --capture-outputs all python long_job.py
```

### Debugging

```bash
duct --log-level DEBUG --colors python script.py
```

### Minimal Overhead

```bash
duct --sample-interval 2 --report-interval 60 --record-types processes-samples python task.py
```

### Custom Reporting

```bash
duct --summary-format "Time: {wall_clock_time:.1f}s | Memory: {peak_rss!S} | CPU: {average_pcpu:.0f}%" python task.py
```

## Environment Variables

Duct can also be configured via environment variables (overridden by CLI options):

- `DUCT_LOG_LEVEL`: See `--log-level`
- `DUCT_OUTPUT_PREFIX`: See `--output-prefix`
- `DUCT_SUMMARY_FORMAT`: See `--summary-format`
- `DUCT_SAMPLE_INTERVAL`: See `--sample-interval`
- `DUCT_REPORT_INTERVAL`: See `--report-interval`
- `DUCT_CAPTURE_OUTPUTS`: See `--capture-outputs`
- `DUCT_MESSAGE`: See `--message`

**Example**:
```bash
export DUCT_SAMPLE_INTERVAL=0.5
export DUCT_REPORT_INTERVAL=2
duct python task.py  # Uses environment values
```

## Output Files

Duct creates these files (based on `--output-prefix`):

- `*_stdout.log`: Captured standard output
- `*_stderr.log`: Captured standard error
- `*_usage.jsonl`: Resource usage samples (JSON Lines format)

**Reading logs**:
```bash
# View stdout
cat .duct/logs/*_stdout.log

# View stderr
cat .duct/logs/*_stderr.log

# Analyze usage (requires con-duct[all])
con-duct pp .duct/logs/*_usage.jsonl
con-duct plot .duct/logs/*_usage.jsonl --output plot.png
```

## Tips and Best Practices

1. **Match intervals to task duration**: Short tasks need short intervals
2. **Reduce overhead for long tasks**: Increase sample-interval for jobs > 1 hour
3. **Use meaningful output prefixes**: Include experiment name, date, parameters
4. **Set --message for batch jobs**: Label runs for later identification
5. **Combine with datalad run**: Get both provenance and resource tracking
6. **Use --colors for terminal**: Easier to spot issues
7. **Check logs location**: Default is `.duct/logs/` in current directory

## Next Steps

- See practical examples in [Example 01](../examples/01-basic-script/)
- Learn about DataLad integration in [DataLad Run Primer](datalad-run-primer.md)
- Explore different monitoring patterns in gallery examples

## Further Reading

- [Duct GitHub Repository](https://github.com/con/duct)
- [Duct Documentation](https://github.com/con/duct#readme)
- Run `duct --help` for complete option list
