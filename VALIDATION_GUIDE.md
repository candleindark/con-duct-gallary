# Validation Guide for Duct + DataLad Run Gallery

This guide provides validation procedures for all 12 examples (Tasks T039-T042).

## Prerequisites for Validation

Before validating examples, ensure:

```bash
# Check installations
duct --version        # Should show >= 0.8.0
datalad --version     # Should show >= 0.18.0
python3 --version     # Should show >= 3.10
git annex version     # Should show git-annex is installed

# Verify git config
git config --global user.name
git config --global user.email
```

## Validation Status

- [ ] **T039**: Basic examples (01-03) validated
- [ ] **T040**: Intermediate examples (04-09) validated  
- [ ] **T041**: Advanced examples (10-12) validated
- [ ] **T042**: Quickstart scenarios validated

---

## T039: Validate Basic Examples (01-03)

### Example 01: basic-script

```bash
cd examples/01-basic-script
rm -rf .git .datalad .duct output.txt

# Initialize dataset
datalad create -c text2git .

# Run with duct monitoring
duct --sample-interval 0.5 --report-interval 1 \
  datalad run -m "Count words in input file" \
  -i input.txt \
  -o output.txt \
  python script.py input.txt output.txt
```

**Expected Results**:
- ✅ Exit code 0
- ✅ output.txt created with word count
- ✅ Git commit created: `git log --oneline | head -1`
- ✅ Duct logs in .duct/logs/
- ✅ Execution time ~2-5 seconds
- ✅ Memory usage ~45-50 MB

**Verification**:
```bash
cat output.txt                    # Should show "Word count: 42"
git log --oneline                 # Should show run record
ls .duct/logs/                    # Should show 3 log files
git show HEAD | grep "inputs"     # Should show input.txt tracked
```

### Example 02: data-transformation

```bash
cd examples/02-data-transformation
rm -rf .git .datalad .duct transformed.csv

datalad create -c text2git .

duct --sample-interval 0.5 --report-interval 2 \
  datalad run -m "Transform data: filter and compute" \
  -i data.csv \
  -o transformed.csv \
  python transform.py data.csv transformed.csv
```

**Expected Results**:
- ✅ Exit code 0
- ✅ transformed.csv created
- ✅ 75 rows in output (filtered from 100)
- ✅ value_squared column added
- ✅ Execution time ~3-7 seconds

**Verification**:
```bash
wc -l data.csv transformed.csv    # 100 vs 75 rows
head -5 transformed.csv            # Check structure with value_squared
git diff --name-only HEAD~1 HEAD  # Should show transformed.csv
```

### Example 03: image-processing

```bash
cd examples/03-image-processing
rm -rf .git .datalad .duct processed/

datalad create -c text2git .
mkdir -p processed

duct --sample-interval 0.5 --report-interval 2 \
  datalad run -m "Process images: resize and filter" \
  -i 'images/*.txt' \
  -o 'processed/*.txt' \
  python process_images.py images/ processed/
```

**Expected Results**:
- ✅ Exit code 0
- ✅ 5 files in processed/ directory
- ✅ Files are uppercase versions of originals
- ✅ Execution time ~5-15 seconds

**Verification**:
```bash
ls processed/*.txt | wc -l        # Should be 5
diff <(cat images/sample_1.txt | tr '[:lower:]' '[:upper:]') processed/sample_1.txt
```

---

## T040: Validate Intermediate Examples (04-09)

### Example 04: analysis-workflow

```bash
cd examples/04-analysis-workflow
rm -rf .git .datalad .duct results.txt

datalad create -c text2git .

duct --sample-interval 0.5 --report-interval 1 \
  datalad run -m "Statistical analysis of dataset" \
  -i dataset/data.txt \
  -o results.txt \
  python analyze.py dataset/data.txt results.txt
```

**Expected Results**:
- ✅ Exit code 0
- ✅ results.txt with statistics (mean, median, stdev, etc.)
- ✅ Execution time ~5-10 seconds

**Verification**:
```bash
grep "Mean:" results.txt
grep "Count: 100" results.txt
```

### Example 05: memory-intensive

```bash
cd examples/05-memory-intensive
rm -rf .git .datalad .duct memory_report.txt

datalad create -c text2git .

duct --sample-interval 0.2 --report-interval 1 \
  datalad run -m "Memory-intensive computation (100MB)" \
  -o memory_report.txt \
  python compute.py --size 100 --output memory_report.txt
```

**Expected Results**:
- ✅ Exit code 0
- ✅ Peak RSS ~100+ MB (script allocates 100MB)
- ✅ memory_report.txt created
- ✅ Execution time ~5-15 seconds

**Verification**:
```bash
cat memory_report.txt
# Check duct summary shows Peak RSS > 100MB
```

### Example 06: io-heavy

```bash
cd examples/06-io-heavy
rm -rf .git .datalad .duct processed/

datalad create -c text2git .
mkdir -p processed

duct --sample-interval 0.5 --report-interval 2 \
  datalad run -m "Process large files batch" \
  -i 'large_files/*.txt' \
  -o 'processed/*.txt' \
  python process_files.py large_files/ processed/
```

**Expected Results**:
- ✅ Exit code 0
- ✅ 5 processed files created
- ✅ Files are uppercase versions
- ✅ Execution time ~10-20 seconds

### Example 07: batch-processing

```bash
cd examples/07-batch-processing
rm -rf .git .datalad .duct outputs/

datalad create -c text2git .
mkdir -p outputs

duct --sample-interval 0.5 --report-interval 2 \
  datalad run -m "Batch process all input files" \
  -i 'inputs/*.txt' \
  -o 'outputs/*.txt' \
  bash batch.sh inputs outputs
```

**Expected Results**:
- ✅ Exit code 0
- ✅ 10 output files created
- ✅ Each has timestamp header + uppercase content
- ✅ Execution time ~15-25 seconds

### Example 08: parallel-tasks

```bash
cd examples/08-parallel-tasks
rm -rf .git .datalad .duct results.txt

datalad create -c text2git .

duct --sample-interval 0.5 --report-interval 1 \
  datalad run -m "Parallel computation with 4 workers" \
  -o results.txt \
  python parallel.py --workers 4 --output results.txt
```

**Expected Results**:
- ✅ Exit code 0
- ✅ CPU usage may exceed 100% (multi-core)
- ✅ results.txt shows 4 completed tasks
- ✅ Execution time ~10-20 seconds

**Verification**:
```bash
grep "Workers: 4" results.txt
grep "Tasks completed: 4" results.txt
```

### Example 09: long-computation

```bash
cd examples/09-long-computation
rm -rf .git .datalad .duct long_results.txt

datalad create -c text2git .

# Use shorter duration for testing (10s instead of 60s)
duct --sample-interval 1 --report-interval 3 \
  datalad run -m "Long computation (10 seconds test)" \
  -o long_results.txt \
  python long_task.py --duration 10 --output long_results.txt
```

**Expected Results**:
- ✅ Exit code 0
- ✅ Progress messages every 10s (if full 60s run)
- ✅ Execution time ~10-12 seconds (for test)
- ✅ Multiple duct report intervals visible

**Note**: For full validation, run with `--duration 60` (1-2 minutes).

---

## T041: Validate Advanced Examples (10-12)

### Example 10: pipeline-step

```bash
cd examples/10-pipeline-step
rm -rf .git .datalad .duct preprocessed.txt transformed.txt

datalad create -c text2git .

# Step 1
duct --sample-interval 0.5 --report-interval 1 \
  datalad run -m "Pipeline step 1: preprocess" \
  -i config.json \
  -o preprocessed.txt \
  python step.py --config config.json --step preprocess --output preprocessed.txt

# Step 2 (uses step 1 output)
duct --sample-interval 0.5 --report-interval 1 \
  datalad run -m "Pipeline step 2: transform" \
  -i preprocessed.txt \
  -o transformed.txt \
  python step.py --step transform --input preprocessed.txt --output transformed.txt
```

**Expected Results**:
- ✅ Both steps exit code 0
- ✅ Two commits in git history
- ✅ preprocessed.txt created from config
- ✅ transformed.txt created from preprocessed.txt
- ✅ Provenance chain visible: `git log --oneline`

**Verification**:
```bash
git log --oneline               # Should show 2 run records
cat preprocessed.txt
cat transformed.txt
datalad diff --from HEAD~1      # Shows step 2 used preprocessed.txt
```

### Example 11: custom-output

```bash
cd examples/11-custom-output
rm -rf .git .datalad .duct

datalad create -c text2git .

# Test different output formats
echo "=== Default format ==="
duct datalad run -m "Default summary" python task.py

echo -e "\n=== Concise format ==="
duct --summary-format "Time: {wall_clock_time:.2f}s | Peak Memory: {peak_rss!S}" \
  datalad run -m "Concise summary" python task.py

echo -e "\n=== CSV format ==="
duct --summary-format "{wall_clock_time},{peak_rss},{average_pcpu}" \
  datalad run -m "CSV summary" python task.py
```

**Expected Results**:
- ✅ All 3 runs succeed
- ✅ Different summary formats displayed
- ✅ 3 commits in git history
- ✅ Each format shows same underlying data differently

**Verification**:
```bash
git log --oneline | head -3     # 3 different run messages
```

### Example 12: rerun-demo

```bash
cd examples/12-rerun-demo
rm -rf .git .datalad .duct analysis_results.txt

datalad create -c text2git .

# Initial run
echo "=== Initial run ==="
duct --sample-interval 0.5 --report-interval 1 \
  datalad run -m "Initial analysis run" \
  -i data_input.txt \
  -o analysis_results.txt \
  python analysis.py data_input.txt analysis_results.txt

# Note the checksum
CHECKSUM1=$(grep "checksum:" analysis_results.txt | awk '{print $3}')
echo "Initial checksum: $CHECKSUM1"

# Rerun
echo -e "\n=== Rerun (should be identical) ==="
duct --sample-interval 0.5 --report-interval 1 \
  datalad rerun

# Check checksum matches
CHECKSUM2=$(grep "checksum:" analysis_results.txt | awk '{print $3}')
echo "Rerun checksum: $CHECKSUM2"

if [ "$CHECKSUM1" = "$CHECKSUM2" ]; then
    echo "✅ Perfect reproduction - checksums match!"
else
    echo "❌ Checksums differ - reproduction failed"
fi
```

**Expected Results**:
- ✅ Both runs exit code 0
- ✅ Checksums match (deterministic computation)
- ✅ Git shows original + rerun commits
- ✅ Resource usage similar between runs

**Verification**:
```bash
git log --oneline | head -2
datalad diff --from HEAD~1     # Should show no differences
```

---

## T042: Quickstart Validation Scenarios

### Scenario 1: Documentation Completeness

```bash
# All docs exist
ls docs/installation.md
ls docs/datalad-run-primer.md
ls docs/duct-options.md
ls docs/troubleshooting.md

# All examples have READMEs
for i in {01..12}; do
    find examples/$i* -name README.md
done

# All have scripts
find examples -name "*.py" -o -name "*.sh" | wc -l  # Should be >= 12
```

### Scenario 2: Link Validation

```bash
# Check all markdown links in examples
grep -r "](../" examples/*/README.md
grep -r "](../../docs/" examples/*/README.md

# Verify each link resolves to an existing file
```

**Common Issues to Check**:
- Wrong path depth (too many or too few `../`)
- File renamed but link not updated
- Case sensitivity on different platforms

### Scenario 3: Cross-Platform Check

Run Example 01 on available platforms:
- [ ] Linux
- [ ] macOS  
- [ ] Windows/WSL2

All should produce same results (same word count, similar resource usage).

### Scenario 4: Installation Guide Accuracy

Follow `docs/installation.md` step-by-step to verify:
- [ ] All installation commands work
- [ ] Version checks work
- [ ] Test commands execute successfully
- [ ] Troubleshooting section is helpful

---

## Validation Checklist

After running all tests:

**Basic Examples (T039)**:
- [ ] Example 01 executes successfully
- [ ] Example 02 executes successfully
- [ ] Example 03 executes successfully
- [ ] All produce expected outputs
- [ ] Duct logs generated correctly
- [ ] DataLad run records created

**Intermediate Examples (T040)**:
- [ ] Examples 04-09 all execute
- [ ] Resource patterns match descriptions
- [ ] No errors or warnings
- [ ] All outputs created as documented

**Advanced Examples (T041)**:
- [ ] Pipeline chaining works (10)
- [ ] Custom formats work (11)
- [ ] Rerun produces identical results (12)

**Quickstart (T042)**:
- [ ] Documentation is complete
- [ ] Examples work as documented
- [ ] Links all resolve correctly
- [ ] Installation guide is accurate

## Troubleshooting Validation Failures

If validation fails:

1. **Check prerequisites**: Verify duct, datalad, git-annex versions
2. **Review error messages**: Look for missing files, permission issues
3. **Check git config**: User name and email must be set
4. **Consult troubleshooting**: See docs/troubleshooting.md
5. **Platform differences**: Some timing/resource values may vary by system

## Success Criteria

Gallery validation is complete when:
- ✅ All 12 examples execute without errors
- ✅ Outputs match documented expectations
- ✅ Duct logs are generated correctly
- ✅ DataLad provenance is recorded
- ✅ Documentation is accurate and complete
- ✅ All internal links work

**Estimated validation time**: 45-60 minutes for all examples
