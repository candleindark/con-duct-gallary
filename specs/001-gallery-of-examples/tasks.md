# Tasks: Duct + DataLad Run Gallery

**Input**: Design documents from `/specs/001-gallery-of-examples/`
**Prerequisites**: plan.md ✓, research.md ✓, data-model.md ✓, quickstart.md ✓

## Execution Flow (main)
```
1. Load plan.md from feature directory
   → ✓ Loaded: duct + DataLad run integration gallery
   → ✓ Tech stack: Python 3.10+, Bash, Markdown, duct, DataLad, git-annex
   → ✓ Structure: examples/ directory with 12 examples
2. Load optional design documents:
   → ✓ research.md: 10 technical decisions on duct+datalad integration
   → ✓ data-model.md: Example structure, README template, metadata
   → ✓ quickstart.md: Validation scenarios
   → ⏭ contracts/: N/A (documentation project)
3. Generate tasks by category:
   → Setup: Repository structure, README, .gitignore
   → Documentation: Installation, primers, troubleshooting
   → Examples: 12 examples of duct datalad run patterns
   → Integration: Main README index, cross-links
   → Validation: Test all examples execute correctly
4. Apply task rules:
   → Different examples = mark [P] for parallel
   → Documentation files = [P] (independent)
   → Integration after examples created
5. Number tasks sequentially (T001-T042)
6. Generate dependency graph
7. ✓ Task completeness validated
8. Return: SUCCESS (tasks ready for execution)
```

## Format: `[ID] [P?] Description`
- **[P]**: Can run in parallel (different files, no dependencies)
- Include exact file paths in descriptions
- Follow TDD-like approach: Documentation/structure before content

## Path Conventions
- Repository root: `con-duct-gallary/`
- Examples: `examples/NN-name/`
- Documentation: `docs/`
- All paths relative to repository root

---

## Phase 3.1: Setup & Infrastructure

- [ ] **T001** Create base repository structure
  - **Files**: `examples/`, `docs/`, `.gitignore`
  - **Dependencies**: None
  - **Description**: Initialize directory structure. Create examples/ and docs/ directories. Create .gitignore to exclude duct logs (.duct/), Python cache (__pycache__/, *.pyc), and temporary files.

- [ ] **T002** Create main README skeleton
  - **Files**: `README.md`
  - **Dependencies**: T001
  - **Description**: Create main README.md with skeleton structure: Project Overview, Installation (placeholder), Quick Start (placeholder), Example Index (placeholder), Understanding the Integration (placeholder), Contributing (placeholder), Resources.

- [ ] **T003** Create CONTRIBUTING guide
  - **Files**: `CONTRIBUTING.md`
  - **Dependencies**: T001
  - **Description**: Create CONTRIBUTING.md with guidelines for adding new examples: structure requirements, README template, naming conventions, PR process.

---

## Phase 3.2: Core Documentation [P]

- [ ] **T004** [P] Write installation guide
  - **Files**: `docs/installation.md`
  - **Dependencies**: T001
  - **Description**: Create comprehensive installation guide covering: duct installation (`pip install con-duct`), DataLad installation (platform-specific), git-annex setup, version verification commands, troubleshooting common install issues.

- [ ] **T005** [P] Write DataLad run primer
  - **Files**: `docs/datalad-run-primer.md`
  - **Dependencies**: T001
  - **Description**: Create intro guide to `datalad run`: what it does, provenance tracking concept, basic syntax, input/output specification, message annotation, how it differs from regular commands, rerun capability.

- [ ] **T006** [P] Write duct options reference
  - **Files**: `docs/duct-options.md`
  - **Dependencies**: T001
  - **Description**: Document common duct options: --sample-interval, --report-interval, --output-prefix, --capture-outputs, --summary-format, --fail-time. Include examples and when to use each.

- [ ] **T007** [P] Write troubleshooting guide
  - **Files**: `docs/troubleshooting.md`
  - **Dependencies**: T001
  - **Description**: Create troubleshooting guide covering: duct not found, DataLad installation issues, git-annex problems, permission errors, log file locations, common error messages, platform-specific issues (WSL, macOS).

---

## Phase 3.3: Example Creation - Basic & Core (01-06)

### Example 01: basic-script

- [ ] **T008** [P] Create Example 01 README
  - **Files**: `examples/01-basic-script/README.md`
  - **Dependencies**: T001
  - **Description**: Write README for basic-script example following template from data-model.md. Demonstrate simplest `duct datalad run` pattern with Python computation. Include: overview, DataLad run concept, duct monitoring value, setup, command breakdown, expected output, verification steps.

- [ ] **T009** [P] Create Example 01 script and data
  - **Files**: `examples/01-basic-script/script.py`, `examples/01-basic-script/input.txt`
  - **Dependencies**: T001
  - **Description**: Create simple Python 3.10+ script that reads input.txt, performs basic computation (e.g., word count, sum numbers), writes output. Include docstring and argparse for duration parameter.

### Example 02: data-transformation

- [ ] **T010** [P] Create Example 02 README
  - **Files**: `examples/02-data-transformation/README.md`
  - **Dependencies**: T001
  - **Description**: Write README for data-transformation example. Focus on I/O tracking and DataLad input/output specification. Explain `-i` and `-o` options in `datalad run`.

- [ ] **T011** [P] Create Example 02 script and data
  - **Files**: `examples/02-data-transformation/transform.py`, `examples/02-data-transformation/data.csv`
  - **Dependencies**: T001
  - **Description**: Create Python script that transforms CSV data (e.g., filter rows, add columns, aggregate). Include sample data.csv with ~100 rows. Script should read input, transform, write output.

### Example 03: image-processing

- [ ] **T012** [P] Create Example 03 README
  - **Files**: `examples/03-image-processing/README.md`
  - **Dependencies**: T001
  - **Description**: Write README for image-processing example. Highlight memory usage patterns with images. Explain how duct tracks memory spikes during image loading/processing.

- [ ] **T013** [P] Create Example 03 script and images
  - **Files**: `examples/03-image-processing/process_images.py`, `examples/03-image-processing/images/sample*.txt`
  - **Dependencies**: T001
  - **Description**: Create Python script using PIL/Pillow (if available) or simple text-based image simulation. Include 3-5 small sample images or text files simulating images. Process with resize/filter operation.

### Example 04: analysis-workflow

- [ ] **T014** [P] Create Example 04 README
  - **Files**: `examples/04-analysis-workflow/README.md`
  - **Dependencies**: T001
  - **Description**: Write README for analysis-workflow example. Focus on CPU patterns during data analysis. Show how duct reveals computation bottlenecks.

- [ ] **T015** [P] Create Example 04 script and dataset
  - **Files**: `examples/04-analysis-workflow/analyze.py`, `examples/04-analysis-workflow/dataset/data.txt`
  - **Dependencies**: T001
  - **Description**: Create analysis script performing statistical computations (mean, std, correlations on numerical data). Include sample dataset with numerical values.

### Example 05: memory-intensive

- [ ] **T016** [P] Create Example 05 README
  - **Files**: `examples/05-memory-intensive/README.md`
  - **Dependencies**: T001
  - **Description**: Write README for memory-intensive example. Emphasize peak memory tracking. Explain RSS vs VSZ, peak vs average memory.

- [ ] **T017** [P] Create Example 05 script
  - **Files**: `examples/05-memory-intensive/compute.py`
  - **Dependencies**: T001
  - **Description**: Create Python script that allocates significant memory (configurable, default 100MB). Use numpy arrays or list allocations. Include --size parameter to control memory usage.

### Example 06: io-heavy

- [ ] **T018** [P] Create Example 06 README
  - **Files**: `examples/06-io-heavy/README.md`
  - **Dependencies**: T001
  - **Description**: Write README for io-heavy example. Focus on I/O bandwidth measurement. Explain how duct tracks file operations.

- [ ] **T019** [P] Create Example 06 script and files
  - **Files**: `examples/06-io-heavy/process_files.py`, `examples/06-io-heavy/large_files/file*.txt`
  - **Dependencies**: T001
  - **Description**: Create script that reads/writes multiple files. Generate 3-5 text files (~1MB each). Script processes files sequentially or in batch.

---

## Phase 3.4: Example Creation - Advanced (07-12)

### Example 07: batch-processing

- [ ] **T020** [P] Create Example 07 README
  - **Files**: `examples/07-batch-processing/README.md`
  - **Dependencies**: T001
  - **Description**: Write README for batch-processing example. Show batch efficiency monitoring. Explain iteration patterns with datalad run.

- [ ] **T021** [P] Create Example 07 script and inputs
  - **Files**: `examples/07-batch-processing/batch.sh`, `examples/07-batch-processing/inputs/*.txt`
  - **Dependencies**: T001
  - **Description**: Create bash script that processes multiple input files in loop. Generate 5-10 small input files. Script performs simple operation on each.

### Example 08: parallel-tasks

- [ ] **T022** [P] Create Example 08 README
  - **Files**: `examples/08-parallel-tasks/README.md`
  - **Dependencies**: T001
  - **Description**: Write README for parallel-tasks example. Highlight multi-core CPU usage tracking. Explain how duct monitors parallel processes.

- [ ] **T023** [P] Create Example 08 script
  - **Files**: `examples/08-parallel-tasks/parallel.py`
  - **Dependencies**: T001
  - **Description**: Create Python script using multiprocessing or concurrent.futures. Spawn 2-4 worker processes performing computation. Show parallel CPU usage.

### Example 09: long-computation

- [ ] **T024** [P] Create Example 09 README
  - **Files**: `examples/09-long-computation/README.md`
  - **Dependencies**: T001
  - **Description**: Write README for long-computation example (marked as 1-2 minutes duration). Explain report-interval usage for long tasks. Show periodic resource reporting.

- [ ] **T025** [P] Create Example 09 script
  - **Files**: `examples/09-long-computation/long_task.py`
  - **Dependencies**: T001
  - **Description**: Create Python script with configurable duration (default 60s). Performs iterative computation. Include progress indicators.

### Example 10: pipeline-step

- [ ] **T026** [P] Create Example 10 README
  - **Files**: `examples/10-pipeline-step/README.md`
  - **Dependencies**: T001
  - **Description**: Write README for pipeline-step example. Show how duct tracks individual pipeline components. Explain chaining datalad run commands.

- [ ] **T027** [P] Create Example 10 script and config
  - **Files**: `examples/10-pipeline-step/step.py`, `examples/10-pipeline-step/config.json`
  - **Dependencies**: T001
  - **Description**: Create pipeline step script that reads config, processes data, writes results. Include sample config.json.

### Example 11: custom-output

- [ ] **T028** [P] Create Example 11 README
  - **Files**: `examples/11-custom-output/README.md`
  - **Dependencies**: T001
  - **Description**: Write README for custom-output example. Demonstrate duct --summary-format option. Show custom output templates and formatting.

- [ ] **T029** [P] Create Example 11 script
  - **Files**: `examples/11-custom-output/task.py`
  - **Dependencies**: T001
  - **Description**: Create simple task script. README focuses on duct output customization, not script complexity.

### Example 12: rerun-demo

- [ ] **T030** [P] Create Example 12 README
  - **Files**: `examples/12-rerun-demo/README.md`
  - **Dependencies**: T001
  - **Description**: Write README for rerun-demo example. Explain datalad rerun capability. Show how to re-execute with duct monitoring for comparison.

- [ ] **T031** [P] Create Example 12 script
  - **Files**: `examples/12-rerun-demo/analysis.py`
  - **Dependencies**: T001
  - **Description**: Create analysis script suitable for rerunning. Include deterministic computation that can be verified across runs.

---

## Phase 3.5: Integration & Main Documentation

- [ ] **T032** Build main README introduction
  - **Files**: `README.md`
  - **Dependencies**: T002, T004
  - **Description**: Complete README introduction sections: Project Overview (explain duct+DataLad value), Installation (link to docs/installation.md), Quick Start (simple first example walkthrough using 01-basic-script).

- [ ] **T033** Create example index table
  - **Files**: `README.md`
  - **Dependencies**: T008, T010, T012, T014, T016, T018, T020, T022, T024, T026, T028, T030
  - **Description**: Build comprehensive example index table with columns: #, Example Name, Computational Pattern, Duct Focus, DataLad Focus, Duration, Difficulty. Include all 12 examples.

- [ ] **T034** Write "Understanding the Integration" section
  - **Files**: `README.md`
  - **Dependencies**: T002, T005, T006
  - **Description**: Add section explaining how duct and DataLad complement each other: duct provides resource insights, DataLad provides provenance, combined they give complete workflow understanding. Include command pattern anatomy diagram.

- [ ] **T035** Add command pattern breakdown
  - **Files**: `README.md`
  - **Dependencies**: T034
  - **Description**: Create visual/textual breakdown of `duct [opts] datalad run [opts] [command]` showing three layers and their purposes.

- [ ] **T036** Create cross-links between examples
  - **Files**: `examples/*/README.md`
  - **Dependencies**: T008, T010, T012, T014, T016, T018, T020, T022, T024, T026, T028, T030
  - **Description**: Add "Next Steps" / "Related Examples" sections to each example README. Create logical learning paths (e.g., 01→02→04, 05→03, 07→08, etc.).

- [ ] **T037** Add resources and links
  - **Files**: `README.md`
  - **Dependencies**: T002
  - **Description**: Complete Resources section with links to: duct documentation, duct GitHub, DataLad documentation, DataLad handbook, git-annex docs, related blog posts.

- [ ] **T038** Validate all internal links
  - **Files**: (all markdown files)
  - **Dependencies**: T036, T037
  - **Description**: Check all relative links in READMEs work correctly. Verify example links, docs links, cross-references.

---

## Phase 3.6: Validation & Testing

- [ ] **T039** [P] Test basic examples (01-03)
  - **Files**: (validation only)
  - **Dependencies**: T008, T009, T010, T011, T012, T013
  - **Description**: Execute examples 01-03 following their READMEs. Verify: dataset init works, duct datalad run command succeeds, duct logs generated, DataLad run-record created, output matches documentation, execution time < 30s.

- [ ] **T040** [P] Test intermediate examples (04-09)
  - **Files**: (validation only)
  - **Dependencies**: T014, T015, T016, T017, T018, T019, T020, T021, T022, T023, T024, T025
  - **Description**: Execute examples 04-09. Verify commands work, resource patterns match descriptions, provenance tracked correctly. Example 09 may take 1-2 minutes (expected).

- [ ] **T041** [P] Test advanced examples (10-12)
  - **Files**: (validation only)
  - **Dependencies**: T026, T027, T028, T029, T030, T031
  - **Description**: Execute examples 10-12. Verify pipeline chaining (10), custom output formats (11), rerun capability (12). Check datalad diff shows changes.

- [ ] **T042** Run quickstart validation scenarios
  - **Files**: (validation only)
  - **Dependencies**: T039, T040, T041
  - **Description**: Execute validation scenarios from quickstart.md. Verify: installation verification, example execution, navigation, cross-platform compatibility (test on Linux/macOS), completeness checks.

---

## Dependencies Summary

**Sequential Dependencies**:
- T001 (setup) → All other tasks
- T002 (README skeleton) → T032-T038 (integration)
- All example READMEs (T008-T030) → T033 (index), T036 (cross-links)
- T032-T037 → T038 (link validation)
- All example scripts (T009-T031) → T039-T041 (testing)
- T039-T041 → T042 (final validation)

**Parallel Opportunities**:
- T004-T007: Documentation files (no dependencies between them)
- T008-T031: All 12 examples (independent of each other)
- T039-T041: Testing can run in parallel across example groups

---

## Parallel Execution Examples

### Create All Documentation in Parallel
```bash
# After T001 completes, launch T004-T007 together:
Task T004: "Write installation guide in docs/installation.md"
Task T005: "Write DataLad run primer in docs/datalad-run-primer.md"
Task T006: "Write duct options reference in docs/duct-options.md"
Task T007: "Write troubleshooting guide in docs/troubleshooting.md"
```

### Create All Examples in Parallel
```bash
# After T001 completes, launch T008-T031 together (24 tasks):
Task T008: "Create Example 01 README"
Task T009: "Create Example 01 script"
Task T010: "Create Example 02 README"
# ... all 12 examples
Task T031: "Create Example 12 script"
```

### Test All Examples in Parallel
```bash
# After examples complete, launch T039-T041 together:
Task T039: "Test basic examples (01-03)"
Task T040: "Test intermediate examples (04-09)"
Task T041: "Test advanced examples (10-12)"
```

---

## Task Execution Notes

1. **No TDD Required**: This is a documentation/example project. Examples are demonstrated code, not tested code. Validation happens via manual execution.

2. **DataLad Datasets**: Some examples may need `datalad create` in example directory. This is documented in their READMEs, not separate tasks.

3. **Execution Order**: Recommended to do T001-T007 (setup+docs) first, then T008-T031 (examples in parallel), then T032-T038 (integration), finally T039-T042 (validation).

4. **Estimated Time**: 
   - Setup & Docs (T001-T007): ~2 hours
   - Examples (T008-T031): ~8-12 hours (or 2-3 hours if parallelized across team)
   - Integration (T032-T038): ~2 hours
   - Validation (T039-T042): ~1-2 hours
   - **Total**: ~15-20 hours (sequential) or ~7-9 hours (parallelized)

5. **Commit Strategy**: Commit after each example is complete (README + script). Use conventional commits: `docs: add example 01-basic-script`, `docs: add installation guide`, etc.

---

## Task Completion Checklist

**Setup Phase**: 3 tasks (T001-T003)
**Documentation Phase**: 4 tasks (T004-T007) [P]
**Example Creation**: 24 tasks (T008-T031) [P]
**Integration Phase**: 7 tasks (T032-T038)
**Validation Phase**: 4 tasks (T039-T042) [P]

**Total**: 42 tasks
**Parallelizable**: 32 tasks (76%)
**Sequential**: 10 tasks (24%)
