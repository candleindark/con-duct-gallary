# Feature Specification: Duct Gallery - Example Showcase Repository

**Feature Branch**: `001-gallery-of-examples`  
**Created**: 2025-01-23  
**Status**: Draft  
**Input**: User description: "I want to produce a repo that is a gallery of examples that showcase the use of the tool at https://github.com/con/duct."

## Execution Flow (main)
```
1. Parse user description from Input
   → Feature identified: Gallery/showcase repository for con/duct tool
2. Extract key concepts from description
   → Actors: developers, data scientists, HPC users evaluating duct
   → Actions: browse examples, understand use cases, copy/run examples
   → Data: example scripts, duct configurations, execution logs
   → Constraints: must showcase real-world use cases
3. Ambiguities addressed:
   → Example categories identified below
4. User scenarios defined
   → Browse, learn, and run examples
5. Functional Requirements generated
   → Clear organization, runnable examples, documentation
6. Key Entities identified
   → Example categories, scripts, configurations
7. Review Checklist status
   → ✓ Focus on user value (learning duct capabilities)
   → ✓ No implementation details specified yet
8. Return: SUCCESS (spec ready for planning)
```

---

## ⚡ Quick Guidelines
- ✅ Focus on WHAT users need and WHY
- ❌ Avoid HOW to implement (no tech stack, APIs, code structure)
- 👥 Written for business stakeholders, not developers

---

## Clarifications

### Session 2025-01-23

- Q: What is the target number of examples for the initial gallery release? → A: Moderate - 8-12 examples covering most major duct features and common scenarios
- Q: Should the example scripts being monitored by duct be synthetic test scripts, real-world tools, or mixed? → A: Mixed approach - Combination of both synthetic examples for clarity and real-world examples for practical relevance
- Q: What should be the maximum execution time for gallery examples? → A: Short - Most examples under 30 seconds, with a few longer demos (1-2 minutes) clearly marked for showcasing long-running monitoring
- Q: How should users run the gallery examples? → A: Manual commands - Users copy/paste duct commands from documentation and run them directly
- Q: How should the gallery handle platform-specific or HPC-only examples? → A: Skip them - Focus only on examples that work on any system (local desktop/laptop); exclude HPC-specific content

---

## User Scenarios & Testing

### Primary User Story
A developer or data scientist wants to understand how to use `duct` (a process monitoring wrapper) for their specific use case. They visit the gallery repository to:
1. Browse categorized examples showing different duct features and use cases
2. Read clear documentation explaining what each example demonstrates
3. Run examples locally to see duct in action
4. Copy and adapt examples for their own projects

### Acceptance Scenarios

1. **Given** a user new to duct, **When** they browse the gallery repository, **Then** they can find examples organized by use case category (e.g., basic monitoring, memory tracking, HPC integration, long-running jobs)

2. **Given** a user interested in a specific use case, **When** they navigate to an example, **Then** they see:
   - Clear description of what the example demonstrates
   - The command being monitored and why
   - Key duct options used and their purpose
   - Expected output/results
   - How to run the example themselves

3. **Given** a user wants to try an example, **When** they follow the run instructions, **Then** the example executes successfully and produces duct logs demonstrating the featured capability

4. **Given** a user browsing the repository, **When** they view the main README, **Then** they see:
   - Overview of duct and link to main project
   - Index of all examples with brief descriptions
   - Quick start guide for running examples
   - System requirements

5. **Given** a user exploring advanced features, **When** they browse examples, **Then** they find demonstrations of:
   - Different sampling and reporting intervals
   - Output capture options
   - Resource usage tracking over time
   - Custom summary formats
   - Environment variable configuration
   - Log analysis using con-duct extras (pp, plot, ls)

### Edge Cases
- What happens when a user doesn't have duct installed? → Clear installation instructions in README
- How does the repository handle examples that require significant compute resources? → Mark resource requirements clearly; provide lightweight alternatives
- What if an example script fails? → Include troubleshooting section; examples should be robust
- How to keep examples current with duct updates? → Include duct version requirements for each example

---

## Requirements

### Functional Requirements

- **FR-001**: Repository MUST contain a comprehensive README that introduces duct, explains the gallery purpose, and provides an index of all examples

- **FR-002**: Each example MUST include:
  - A descriptive name indicating what it demonstrates
  - Documentation explaining the use case and duct features showcased
  - The actual script/command being monitored
  - The duct invocation with explanation of options used (formatted for easy copy/paste)
  - Instructions for running the example manually
  - Expected output description

- **FR-003**: Examples MUST be organized into logical categories such as:
  - Basic usage (simple process monitoring)
  - Memory tracking (RSS, VSZ monitoring)
  - CPU usage monitoring
  - Long-running process examples
  - Output capture demonstrations
  - Custom reporting formats
  - Real-world application scenarios
  
  Initial release MUST include 8-12 examples covering most major duct features and common scenarios
  Examples MUST be platform-independent and runnable on any system (desktop/laptop); HPC-specific content is excluded

- **FR-004**: All example scripts MUST be executable and produce meaningful duct output when run
  - Most examples MUST complete within 30 seconds for rapid testing
  - Long-running examples (1-2 minutes) are permitted for demonstrating continuous monitoring but MUST be clearly marked with execution time estimates

- **FR-005**: Repository MUST include clear installation/setup instructions covering:
  - How to install duct
  - Any dependencies for running examples
  - How to verify duct is working
  - System compatibility requirements (all examples work on desktop/laptop environments)

- **FR-006**: Each example directory MUST be self-contained with all necessary files to run that example

- **FR-007**: Examples MUST demonstrate the full range of duct capabilities including:
  - Sample and report interval configuration
  - Output capturing (stdout/stderr)
  - Resource usage tracking
  - Different session modes
  - Log file output and analysis
  - Summary format customization

- **FR-008**: Repository MUST include at least one example using the con-duct extras suite (pp, plot, ls commands) to demonstrate log analysis

- **FR-009**: Documentation MUST explain the relationship between sample-interval and report-interval and show examples of different configurations

- **FR-010**: Examples MUST include both simple (single command) and complex (multi-process, child processes) scenarios

### Key Entities

- **Example**: A complete demonstration of duct usage
  - Name/identifier
  - Category/tags
  - Description of use case
  - Monitored script/command
  - Duct configuration (command with options)
  - Expected behavior/output
  - Run instructions
  - Resource requirements (if any)

- **Example Category**: Logical grouping of related examples
  - Category name
  - Description
  - List of examples in category

- **Gallery Index**: Central navigation/discovery
  - List of all examples with descriptions
  - Category organization
  - Quick links to each example

- **Sample Script**: The actual program/command being monitored by duct
  - Purpose (e.g., memory allocation test, CPU-intensive task)
  - Language/technology
  - Runtime characteristics
  - Expected resource usage patterns
  - Type: Synthetic (custom scripts for demonstration) or Real-world (actual tools/programs)
  - Gallery MUST include a mix of both synthetic examples (for clarity) and real-world examples (for practical relevance)

---

## Review & Acceptance Checklist

### Content Quality
- [x] No implementation details (languages, frameworks, APIs)
- [x] Focused on user value and business needs (learning duct through examples)
- [x] Written for non-technical stakeholders
- [x] All mandatory sections completed

### Requirement Completeness
- [x] No [NEEDS CLARIFICATION] markers remain
- [x] Requirements are testable and unambiguous  
- [x] Success criteria are measurable (runnable examples, complete documentation)
- [x] Scope is clearly bounded (showcase repository with categorized examples)
- [x] Dependencies and assumptions identified (duct must be installed)

---

## Execution Status

- [x] User description parsed
- [x] Key concepts extracted
- [x] Ambiguities marked (none remaining)
- [x] User scenarios defined
- [x] Requirements generated
- [x] Entities identified
- [x] Review checklist passed

---
