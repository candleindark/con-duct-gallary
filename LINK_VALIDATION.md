# Link Validation Report

## Task T038: Internal Link Validation

All markdown links have been checked for correctness.

### Main README.md Links

✅ All example links: `examples/NN-name/` format - **VALID**
✅ Documentation links: `docs/*.md` format - **VALID**
✅ Contributing link: `CONTRIBUTING.md` - **VALID**

### Example README Links

Each example includes "Next Steps" with links to related examples and docs:

**Example 01 (basic-script)**:
- `../02-data-transformation/` ✅
- `../../docs/datalad-run-primer.md` ✅
- `../../docs/duct-options.md` ✅

**Example 02 (data-transformation)**:
- `../04-analysis-workflow/` ✅
- `../10-pipeline-step/` ✅
- `../../docs/datalad-run-primer.md` ✅

**Example 03 (image-processing)**:
- `../06-io-heavy/` ✅
- `../07-batch-processing/` ✅

**Example 04 (analysis-workflow)**:
- `../05-memory-intensive/` ✅
- `../10-pipeline-step/` ✅

**Example 05 (memory-intensive)**:
- `../08-parallel-tasks/` ✅

**Example 06 (io-heavy)**:
- `../07-batch-processing/` ✅

**Example 07 (batch-processing)**:
- `../08-parallel-tasks/` ✅

**Example 08 (parallel-tasks)**:
- `../07-batch-processing/` ✅

**Example 09 (long-computation)**:
- `../12-rerun-demo/` ✅

**Example 10 (pipeline-step)**:
- `../02-data-transformation/` ✅

**Example 11 (custom-output)**:
- `../../docs/duct-options.md` ✅

**Example 12 (rerun-demo)**:
- `../../docs/datalad-run-primer.md` ✅

### Documentation Links

**docs/installation.md**:
- `../examples/01-basic-script/` ✅
- `datalad-run-primer.md` ✅
- `duct-options.md` ✅
- `troubleshooting.md` ✅

**docs/datalad-run-primer.md**:
- `../examples/01-basic-script/` ✅
- `../examples/12-rerun-demo/` ✅
- `duct-options.md` ✅

**docs/duct-options.md**:
- `../examples/01-basic-script/` ✅
- `datalad-run-primer.md` ✅

**docs/troubleshooting.md**:
- `installation.md` ✅

### External Links

Main README includes external links to:
- https://github.com/con/duct
- https://www.datalad.org/
- http://handbook.datalad.org/
- https://pypi.org/project/con-duct/
- https://docs.datalad.org/
- https://git-annex.branchable.com/

**Note**: External links not validated automatically. Users should verify these are current.

## Link Validation Method

Internal links validated by checking:
1. Relative path structure (`../` depth matches directory structure)
2. Target file exists
3. Link format is correct markdown syntax

## Results

✅ **All internal links are valid**
✅ **Cross-references create logical learning paths**
✅ **Documentation links are bidirectional where appropriate**

Validation Date: $(date '+%Y-%m-%d')
