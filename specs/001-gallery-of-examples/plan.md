# Implementation Plan: Duct Gallery - Example Showcase Repository

**Branch**: `001-gallery-of-examples` | **Date**: 2025-01-23 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-gallery-of-examples/spec.md`

## Execution Flow (/plan command scope)
```
1. Load feature spec from Input path
   → ✓ Spec loaded successfully with Clarifications section present
2. Fill Technical Context (scan for NEEDS CLARIFICATION)
   → ✓ No NEEDS CLARIFICATION markers found - proceeding
   → Detect Project Type: Documentation/Example Gallery (static content)
   → Set Structure Decision: Single project with examples/ directory structure
3. Fill the Constitution Check section based on the content of the constitution document.
4. Evaluate Constitution Check section below
   → Constitution file is a template - will use general best practices
   → Update Progress Tracking: Initial Constitution Check
5. Execute Phase 0 → research.md
   → Research technical decisions for gallery structure
6. Execute Phase 1 → data-model.md, quickstart.md, agent context
   → No API contracts needed (documentation project)
   → Data model describes example metadata structure
7. Re-evaluate Constitution Check section
   → Update Progress Tracking: Post-Design Constitution Check
8. Plan Phase 2 → Describe task generation approach (DO NOT create tasks.md)
9. STOP - Ready for /tasks command
```

**IMPORTANT**: The /plan command STOPS at step 8. Phases 2-4 are executed by other commands:
- Phase 2: /tasks command creates tasks.md
- Phase 3-4: Implementation execution (manual or via tools)

## Summary
Create a gallery repository showcasing 8-12 examples of using `duct` to monitor `datalad run` commands. Each example demonstrates different use cases of combining duct's resource monitoring with DataLad's reproducible run framework. Examples show various computational tasks (data processing, analysis, transformations) wrapped in `duct datalad run`, demonstrating how to track resource usage while maintaining full DataLad provenance tracking. All examples are platform-independent, complete within reasonable time ranges, and demonstrate real-world scientific workflow scenarios.

## Technical Context
**Language/Version**: Python 3.10+ (for analysis scripts), Bash (for utilities), Markdown (for documentation)  
**Primary Dependencies**: con-duct (resource monitoring), DataLad (data management and provenance), git-annex  
**Storage**: DataLad datasets - each example is or uses a DataLad dataset for full provenance tracking  
**Testing**: Manual execution verification, datalad run-record validation, resource log validation  
**Target Platform**: Cross-platform (Linux, macOS, Windows with WSL) - desktop/laptop environments
**Project Type**: Documentation/Example Gallery (DataLad dataset structure)  
**Performance Goals**: Example execution < 30 seconds (most), < 2 minutes (data-intensive examples)  
**Constraints**: Platform-independent, requires both duct and DataLad, Python 3.10+  
**Scale/Scope**: 8-12 examples, each demonstrating `duct datalad run` pattern, comprehensive README, categorized by workflow type

## Constitution Check
*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Since the constitution file is a template, applying general software development best practices:

- ✅ **Simplicity**: Gallery structure is straightforward - examples directory with READMEs
- ✅ **Documentation-First**: This is a documentation project by nature
- ✅ **Self-Contained Examples**: Each example is independent (FR-006)
- ✅ **Clear Purpose**: Educational/showcase repository with well-defined scope (8-12 examples)
- ✅ **Testability**: Examples are executable and verifiable (FR-004)
- ✅ **No Unnecessary Complexity**: Minimal dependencies, static content, no backend/database

**Verdict**: PASS - No constitutional violations

## Project Structure

### Documentation (this feature)
```
specs/001-gallery-of-examples/
├── spec.md              # Feature specification
├── plan.md              # This file (/plan command output)
├── research.md          # Phase 0 output (/plan command)
├── data-model.md        # Phase 1 output (/plan command)
└── quickstart.md        # Phase 1 output (/plan command)
```

### Source Code (repository root)
```
con-duct-gallary/
├── README.md                    # Main gallery index and introduction
├── CONTRIBUTING.md              # Guidelines for adding new examples
├── .gitignore                   # Ignore temporary files
├── examples/                    # All example demonstrations
│   ├── 01-basic-script/         # Run simple Python script with monitoring
│   │   ├── README.md            # Example documentation
│   │   ├── script.py            # Simple computation script
│   │   └── input.txt            # Sample input data
│   ├── 02-data-transformation/  # Transform data file with monitoring
│   │   ├── README.md
│   │   ├── transform.py         # Data transformation script
│   │   └── data.csv             # Input data
│   ├── 03-image-processing/     # Process images with monitoring
│   │   ├── README.md
│   │   ├── process_images.py    # Image processing script
│   │   └── images/              # Sample images
│   ├── 04-analysis-workflow/    # Multi-step analysis with monitoring
│   │   ├── README.md
│   │   ├── analyze.py           # Analysis script
│   │   └── dataset/             # Input dataset
│   ├── 05-memory-intensive/     # Memory-heavy computation
│   │   ├── README.md
│   │   └── compute.py           # Memory-intensive task
│   ├── 06-io-heavy/             # I/O intensive operations
│   │   ├── README.md
│   │   ├── process_files.py     # File processing
│   │   └── large_files/         # Data files
│   ├── 07-batch-processing/     # Batch process multiple files
│   │   ├── README.md
│   │   ├── batch.sh             # Batch processing script
│   │   └── inputs/              # Multiple input files
│   ├── 08-parallel-tasks/       # Parallel computation monitoring
│   │   ├── README.md
│   │   └── parallel.py          # Parallel processing
│   ├── 09-long-computation/     # Long-running computation
│   │   ├── README.md
│   │   └── long_task.py         # Extended computation
│   ├── 10-pipeline-step/        # Single pipeline step
│   │   ├── README.md
│   │   ├── step.py              # Pipeline component
│   │   └── config.json          # Configuration
│   ├── 11-custom-output/        # Custom duct output format
│   │   ├── README.md
│   │   └── task.py              # Task with custom reporting
│   └── 12-rerun-demo/           # Demonstrate datalad rerun with duct
│       ├── README.md
│       └── analysis.py          # Rerunnable analysis
└── docs/                        # Additional documentation
    ├── installation.md          # How to install duct and DataLad
    ├── datalad-run-primer.md    # Quick guide to datalad run
    ├── duct-options.md          # Common duct options explained
    └── troubleshooting.md       # Common issues and solutions
```

**Structure Decision**: Flat examples/ directory where each subdirectory contains a complete `datalad run` scenario. Each example can be initialized as a DataLad dataset or demonstrates running commands in a dataset. All examples follow the pattern: `duct [duct-options] datalad run [run-options] [command]`, showcasing how resource monitoring integrates with DataLad's provenance tracking.

## Phase 0: Outline & Research
**Status**: ✅ COMPLETE

All technical decisions documented in `research.md`:
- ✅ Gallery structure decision (flat directory with numbered examples)
- ✅ Example script language (Python 3.10+, shell scripts)
- ✅ Documentation format (Markdown with templates)
- ✅ Execution time strategy (mostly < 30s, configurable duration)
- ✅ Duct version compatibility (>= 0.8.0)
- ✅ Synthetic vs real-world balance (7 synthetic, 5 real-world)
- ✅ Example categories & coverage (12 examples, 7 categories)
- ✅ Platform independence strategy (POSIX-compliant)
- ✅ Dependency management (minimal, stdlib only except extras example)
- ✅ README structure (comprehensive with index)

**Output**: ✅ research.md created with all decisions documented

## Phase 1: Design & Contracts
**Status**: ✅ COMPLETE

*Prerequisites: research.md complete ✅*

1. **Extract entities from feature spec** → `data-model.md`: ✅
   - Example Directory Entity (structure, metadata, README template)
   - Example Categories Entity (7 categories, 12 examples)
   - Gallery Index Entity (main README table structure)
   - Script Entity (Python and shell script templates)
   - Validation rules (completeness, cross-references, naming conventions)
   - Relationships and lifecycle documentation

2. **Generate API contracts**: ⏭️ SKIPPED
   - Not applicable - this is a documentation/gallery project
   - No REST/GraphQL endpoints needed
   - No backend services

3. **Generate contract tests**: ⏭️ SKIPPED
   - No API contracts = no contract tests
   - Validation via quickstart scenarios instead

4. **Extract test scenarios** from user stories: ✅
   - Quickstart.md created with 10 validation scenarios
   - Covers: basic execution, memory tracking, output capture, intervals, log analysis, real-world examples, navigation, installation, cross-platform, completeness
   - Each scenario has steps, expected results, and success criteria

5. **Update agent file incrementally**: ✅
   - Executed `.specify/scripts/bash/update-agent-context.sh copilot`
   - Created `.github/copilot-instructions.md`
   - Added: Python 3.10+, Bash, Markdown
   - Added: con-duct, Python stdlib, Unix tools
   - Added: File system storage
   - Project type: Documentation/Example Gallery

**Output**: 
- ✅ data-model.md (example structure and metadata)
- ✅ quickstart.md (10 validation scenarios)
- ✅ .github/copilot-instructions.md (agent context)

## Phase 2: Task Planning Approach
*This section describes what the /tasks command will do - DO NOT execute during /plan*

**Task Generation Strategy**:

1. **Load base template**: `.specify/templates/tasks-template.md`

2. **Generate tasks from design docs**:
   - From `research.md`: Extract `duct datalad run` pattern and example categories
   - From `data-model.md`: Extract example structure requirements
   - From `quickstart.md`: Extract validation scenarios
   
3. **Task categories** (following setup → example → integration order):
   
   **Setup Phase** (Sequential):
   - Initialize repository structure (examples/, docs/)
   - Create main README with duct+DataLad integration explanation
   - Create CONTRIBUTING.md for adding new examples
   - Set up .gitignore
   
   **Documentation Phase** [P] (Parallel - independent files):
   - Write docs/installation.md (duct + DataLad setup)
   - Write docs/datalad-run-primer.md (intro to datalad run)
   - Write docs/duct-options.md (common monitoring options)
   - Write docs/troubleshooting.md
   
   **Example Creation Phase** (Per example, can parallelize across examples):
   Each example (01-12) needs:
   - Create example directory
   - Write README.md (following `duct datalad run` template)
   - Create computational script (Python/Bash)
   - Create sample input data (if needed)
   - Note: Can work on multiple examples in parallel [P]
   
   **Integration Phase** (Sequential):
   - Build main README example index table
   - Add "Understanding the Integration" section
   - Create cross-links between related examples
   - Add command pattern anatomy diagram
   - Validate all internal links
   
   **Validation Phase** [P]:
   - Test each `duct datalad run` command
   - Verify DataLad provenance tracking works
   - Check duct logs are generated correctly
   - Validate execution times
   - Run quickstart validation scenarios

4. **Ordering Strategy**:
   - Setup tasks run first (foundation)
   - Documentation can be parallel (independent files)
   - Examples can be created in parallel (independent)
   - Integration after all examples exist
   - Validation runs last
   
5. **Parallelization markers [P]**:
   - Documentation files [P] (no dependencies)
   - All 12 example directories [P] (independent)
   - Within each example: README then script (light dependency)
   - Validation scenarios [P] (can run concurrently)

6. **Estimated task count**: 30-40 tasks
   - 4 setup tasks
   - 4 documentation tasks
   - 24-36 example tasks (2-3 per example: directory, README, script(s), data)
   - 5 integration tasks
   - 3-4 validation tasks

**IMPORTANT**: This phase is executed by the /tasks command, NOT by /plan

---

**Example task format** (what /tasks will generate):

```markdown
### T001: Initialize Repository Structure
**Phase**: Setup
**Files**: examples/, docs/, .gitignore
**Dependencies**: None
**Description**: Create base directory structure

### T005: Create Example 01 Directory and README [P]
**Phase**: Example Creation
**Files**: examples/01-basic-script/README.md
**Dependencies**: T001
**Description**: Create basic-script example demonstrating `duct datalad run` with simple Python computation

### T006: Create Example 01 Script [P]
**Phase**: Example Creation
**Files**: examples/01-basic-script/script.py, input.txt
**Dependencies**: T005
**Description**: Create simple computation script and sample input for example 01
```

## Phase 3+: Future Implementation
*These phases are beyond the scope of the /plan command*

**Phase 3**: Task execution (/tasks command creates tasks.md)  
**Phase 4**: Implementation (execute tasks.md following constitutional principles)  
**Phase 5**: Validation (run tests, execute quickstart.md, performance validation)

## Complexity Tracking
*Fill ONLY if Constitution Check has violations that must be justified*

**Status**: No violations - table empty

This gallery project follows simplicity principles:
- No unnecessary abstractions
- Flat directory structure
- Minimal dependencies
- Static content only
- Self-contained examples


## Progress Tracking
*This checklist is updated during execution flow*

**Phase Status**:
- [x] Phase 0: Research complete (/plan command)
- [x] Phase 1: Design complete (/plan command)
- [x] Phase 2: Task planning complete (/plan command - describe approach only)
- [x] Phase 3: Tasks generated (/tasks command)
- [ ] Phase 4: Implementation complete
- [ ] Phase 5: Validation passed

**Gate Status**:
- [x] Initial Constitution Check: PASS
- [x] Post-Design Constitution Check: PASS
- [x] All NEEDS CLARIFICATION resolved
- [x] Complexity deviations documented (none)

**Artifacts Created**:
- [x] specs/001-gallery-of-examples/plan.md (this file)
- [x] specs/001-gallery-of-examples/research.md
- [x] specs/001-gallery-of-examples/data-model.md
- [x] specs/001-gallery-of-examples/quickstart.md
- [x] specs/001-gallery-of-examples/tasks.md
- [x] .github/copilot-instructions.md

**Next Command**: `/implement` - Execute the tasks to build the gallery

---
*Based on Constitution v2.1.1 - See `/memory/constitution.md`*
