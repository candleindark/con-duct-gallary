# Quickstart: Gallery Validation Scenarios

**Feature**: Duct Gallery - Example Showcase Repository  
**Date**: 2025-01-23  
**Purpose**: Define test scenarios to validate the gallery is working correctly

## Prerequisites

Before running these validation scenarios:

1. ✅ duct is installed: `pip install con-duct`
2. ✅ con-duct extras installed (for scenario 5): `pip install con-duct[all]`
3. ✅ Python 3.10+ is available: `python3 --version`
4. ✅ Repository is cloned: `git clone [repo-url]`

## Validation Scenario 1: Basic Example Execution

**User Story**: As a new user, I want to run the simplest example to verify my duct installation works.

**Steps**:
```bash
cd examples/01-basic-monitoring/
duct --sample-interval 0.5 --report-interval 1 python3 simple_script.py --duration 3
```

**Expected Results**:
- ✅ Script executes without errors
- ✅ Duct shows INFO logs during execution
- ✅ Summary displays at end with:
  - Exit Code: 0 (green if colors enabled)
  - Wall Clock Time: ~3 seconds
  - Memory stats (RSS, VSZ)
  - CPU stats
- ✅ Log files created in `.duct/logs/[timestamp]-[pid]_*`
- ✅ Example completes in < 10 seconds total

**Success Criteria**:
```
Summary: Exit Code: 0
Command: python3 simple_script.py --duration 3
Wall Clock Time: 3.XXX sec
Memory Peak Usage (RSS): [some value]
```

---

## Validation Scenario 2: Memory Tracking Example

**User Story**: As a developer monitoring memory usage, I want to see peak and average memory consumption.

**Steps**:
```bash
cd examples/02-memory-tracking/
duct --sample-interval 0.2 --report-interval 0.5 python3 memory_allocator.py --size 50
```

**Expected Results**:
- ✅ Script allocates ~50MB of memory
- ✅ Duct reports multiple data points (due to short report interval)
- ✅ Summary shows:
  - Peak RSS increases from baseline
  - Average RSS reflects allocation pattern
  - Memory percentage values present
- ✅ Completes in < 15 seconds

**Success Criteria**:
- Peak RSS > 50MB (accounts for Python overhead)
- Average RSS shows realistic memory usage pattern
- No errors or warnings

---

## Validation Scenario 3: Output Capture

**User Story**: As a user running verbose scripts, I want to capture output separately while seeing duct summary.

**Steps**:
```bash
cd examples/04-output-capture/
duct --capture-outputs all python3 verbose_script.py
```

**Expected Results**:
- ✅ Script output NOT visible on terminal during execution (captured)
- ✅ Duct INFO logs visible
- ✅ Summary displays at end
- ✅ Output files created:
  - `.duct/logs/[timestamp]-[pid]_stdout.log` (contains script output)
  - `.duct/logs/[timestamp]-[pid]_stderr.log` (empty or minimal)
  - `.duct/logs/[timestamp]-[pid]_usage.jsonl` (resource logs)

**Success Criteria**:
```bash
# Verify captured output
cat .duct/logs/*_stdout.log
# Should contain the verbose script output
```

---

## Validation Scenario 4: Interval Configuration

**User Story**: As a user monitoring long processes, I want to understand sample vs report intervals.

**Steps**:
```bash
cd examples/06-intervals/
duct --sample-interval 0.5 --report-interval 2 python3 periodic_task.py --duration 10
```

**Expected Results**:
- ✅ Samples taken every 0.5 seconds (internal)
- ✅ Reports printed every 2 seconds (~5 reports for 10s duration)
- ✅ README explains the relationship clearly
- ✅ Example demonstrates that sample-interval ≤ report-interval
- ✅ Completes in ~12 seconds

**Success Criteria**:
- Multiple report lines in duct output (one per 2-second interval)
- Final summary aggregates all samples
- User understands: more frequent sampling = more accurate statistics

---

## Validation Scenario 5: Log Analysis with Extras

**User Story**: As a user analyzing duct logs, I want to use the con-duct extras suite.

**Prerequisites**: `pip install con-duct[all]`

**Steps**:
```bash
cd examples/11-log-analysis/
# First, generate logs
duct --sample-interval 0.5 --report-interval 1 python3 analysis_demo.py --duration 5

# Then analyze with extras
LOG_FILE=$(ls -t .duct/logs/*_usage.jsonl | head -1)

# Pretty print
con-duct pp $LOG_FILE

# List runs
con-duct ls .duct/logs/

# Plot (if matplotlib available)
con-duct plot $LOG_FILE --output memory_plot.png
```

**Expected Results**:
- ✅ `pp` command shows formatted JSON log entries
- ✅ `ls` command lists all runs with summaries
- ✅ `plot` command generates visualization (or shows helpful error if matplotlib missing)
- ✅ README documents each extra command

**Success Criteria**:
- Pretty-printed output is human-readable
- List shows run metadata (time, duration, exit code)
- Plot file created (if dependencies available) or clear error message

---

## Validation Scenario 6: Real-World Example

**User Story**: As a user processing data, I want to monitor a realistic workload.

**Steps**:
```bash
cd examples/09-real-world-data/
duct python3 data_processor.py sample_data.txt
```

**Expected Results**:
- ✅ Script processes sample data file
- ✅ Duct tracks resource usage throughout processing
- ✅ Summary shows realistic stats for data processing task
- ✅ Example demonstrates practical use case
- ✅ Completes in < 30 seconds

**Success Criteria**:
- Exit code 0
- Memory and CPU stats reflect data processing activity
- Output file created by script (if applicable)

---

## Validation Scenario 7: DataLad Integration (Optional)

**User Story**: As a DataLad user, I want to monitor resource usage during dataset operations.

**Prerequisites**: 
- `pip install datalad`
- `datalad --version` shows >= 0.18.0
- git-annex is installed

**Steps**:
```bash
cd examples/07-datalad-clone/

# Monitor cloning a small dataset
duct --sample-interval 0.5 --report-interval 2 bash clone_dataset.sh

# Check example 08 - monitoring datalad get
cd ../08-datalad-get/
duct bash get_files.sh
```

**Expected Results**:
- ✅ `datalad clone` operation is monitored
- ✅ Duct tracks git/git-annex subprocess resource usage
- ✅ Memory usage during metadata operations visible
- ✅ Network I/O reflected in CPU stats
- ✅ Summary shows complete operation stats
- ✅ DataLad dataset is successfully cloned

**Success Criteria**:
```
Summary: Exit Code: 0
Command: bash clone_dataset.sh
[DataLad] Clone successful
Memory/CPU stats reflect git operations
```

**Note**: This scenario is optional - users without DataLad can skip these examples.

---

## Validation Scenario 8: Gallery Navigation

**User Story**: As a new visitor, I want to easily find examples relevant to my needs.

**Steps**:
1. Open main README.md
2. Locate the "Example Index" table
3. Find "Memory Tracking" category
4. Click link to example 02
5. Read example README
6. Follow "Next Steps" link to related example

**Expected Results**:
- ✅ Main README has clear table of contents
- ✅ Example index table shows all 12 examples
- ✅ Categories are clearly labeled
- ✅ Difficulty levels help users choose
- ✅ All links work (no 404s)
- ✅ Related examples form logical learning paths

**Success Criteria**:
- User can find 3 different examples matching their interest in < 2 minutes
- Internal links navigate correctly
- Category groupings make sense

---

## Validation Scenario 8: Installation & Setup

**User Story**: As a new user, I want to install duct and verify it's working.

**Steps** (following main README):
```bash
# Install duct
pip install con-duct

# Verify installation
duct --version

# Run quick verification (from main README)
cd examples/01-basic-monitoring/
duct python3 simple_script.py --duration 3
```

**Expected Results**:
- ✅ Installation succeeds
- ✅ Version command shows duct version >= 0.8.0
- ✅ Quick verification example runs successfully
- ✅ User sees confirmation they're set up correctly

**Success Criteria**:
```
$ duct --version
duct X.X.X

$ duct python3 simple_script.py --duration 3
[INFO logs]
Summary: Exit Code: 0
[stats]
```

---

## Validation Scenario 9: Cross-Platform Compatibility

**User Story**: As a user on macOS/Linux/Windows(WSL), I want examples to work on my system.

**Steps** (run on target platform):
```bash
# Check Python version
python3 --version  # Should be 3.10+

# Run platform-independent example
cd examples/01-basic-monitoring/
duct python3 simple_script.py --duration 3

# Run shell script example (Unix-like systems)
cd examples/10-real-world-compression/
bash compress-demo.sh
```

**Expected Results**:
- ✅ Python examples work on all platforms
- ✅ Shell examples work on Linux/macOS and WSL
- ✅ No platform-specific errors
- ✅ Paths use `os.path` (not hardcoded separators)

**Success Criteria**:
- All Python examples execute successfully
- Shell examples work on Unix-like environments
- README notes Windows users should use WSL

---

## Validation Scenario 10: Example Completeness

**User Story**: As a contributor, I want to verify all examples follow the standard structure.

**Validation Checklist** (for each example):
```bash
# For each example directory:
cd examples/NN-example-name/

# Check structure
[ -f README.md ] && echo "✅ Has README"
[ -f *.py ] || [ -f *.sh ] && echo "✅ Has script"

# Check README sections
grep -q "## Overview" README.md && echo "✅ Has Overview"
grep -q "## Duct Features Showcased" README.md && echo "✅ Has Features"
grep -q "## Quick Start" README.md && echo "✅ Has Quick Start"
grep -q "## Expected Output" README.md && echo "✅ Has Expected Output"

# Verify executability
chmod +x *.py *.sh 2>/dev/null
python3 -m py_compile *.py 2>/dev/null && echo "✅ Python syntax valid"

# Check metadata
grep -q "Category:" README.md && echo "✅ Has Category"
grep -q "Duration:" README.md && echo "✅ Has Duration"
grep -q "Difficulty:" README.md && echo "✅ Has Difficulty"
```

**Expected Results**:
- ✅ All 12 examples pass structure check
- ✅ All READMEs have required sections
- ✅ All scripts are executable and syntactically valid
- ✅ Metadata is complete and consistent

---

## Success Metrics

Gallery is considered validated when:

1. ✅ All 10 validation scenarios pass
2. ✅ All 12 examples execute successfully
3. ✅ Main README provides clear navigation
4. ✅ Installation instructions work from clean environment
5. ✅ Examples complete in documented time ranges
6. ✅ Cross-platform compatibility verified (Linux + macOS minimum)
7. ✅ Log files generated correctly
8. ✅ Extras suite examples work (with con-duct[all] installed)

## Troubleshooting Validation

If validation fails, check:

1. **duct version**: `duct --version` (need >= 0.8.0)
2. **Python version**: `python3 --version` (need >= 3.10)
3. **Permissions**: Scripts executable (`chmod +x *.py`)
4. **Dependencies**: con-duct[all] for extras examples
5. **Log location**: `.duct/logs/` in example directory
6. **Error messages**: Check stderr output for specific issues

## Next Steps After Validation

Once all scenarios pass:
1. Gallery is ready for public use
2. Can add more examples following established patterns
3. Community can contribute using CONTRIBUTING.md guide
4. Consider adding CI/CD to run validation scenarios automatically
