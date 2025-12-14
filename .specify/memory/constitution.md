<!-- SYNC IMPACT REPORT
Version change: 1.0.0 → 1.0.0 (initial creation)
Modified principles: None (new constitution)
Added sections: All sections (initial constitution creation)
Removed sections: None
Templates requiring updates: ⚠ pending - .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
Follow-up TODOs: None
-->
# Todo App Constitution

## Executive Summary

This constitution governs the development of the Todo App during Phase I: In-Memory Python Console Application. It establishes the foundational principles, constraints, and quality standards that will guide the evolution of this application through all five phases (Console → Full-Stack Web → AI Chatbot → Kubernetes Deployment). All development must follow the spec-driven approach using Claude Code, with specifications serving as the authoritative source for implementation.

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)
Implementation must follow specifications precisely; no code may be written without corresponding spec sections. Claude Code agents must generate all code based on formal specifications, not ad-hoc requests. Specifications must include functional requirements, acceptance criteria, and quality standards before any implementation begins.

### II. No Manual Coding Policy
All code must be generated via Claude Code based on specifications; manual coding by humans is strictly prohibited. Human developers serve as specification writers, reviewers, and validators. This constraint ensures reproducibility, maintainability, and adherence to architectural principles throughout the project lifecycle.

### III. Phase I In-Memory Architecture
Application state must remain in-memory only with no file persistence or database connections in Phase I. Data structures must be designed for easy transition to persistent storage in future phases. Console-based UI is required with clean separation between presentation, business logic, and data layers.

### IV. Evolution-Ready Design
Code structure and data models must anticipate future phases (web interface, AI integration, cloud deployment). Functions and data structures should facilitate conversion to REST endpoints and support eventual multi-user scenarios. State management patterns must prepare for eventual stateless operation in web/AI contexts.

### V. Python Quality Standards
Code must comply with PEP 8, include type hints where beneficial, and contain meaningful docstrings for public interfaces. Functions must remain small (under 50 lines), use clear variable names, and follow DRY principles. Error handling must be explicit and user input validation mandatory for all console interactions.

### VI. Functional Completeness Requirements
All five basic features must be implemented: Add Task, Delete Task, Update Task, View Task List, and Mark as Complete. Each feature must include proper error handling, validation, and user feedback. The console interface must provide clear commands and informative error messages for all operations.

## User Experience Principles (Console UI)

**CLI Interaction Patterns**: Command structure must follow intuitive patterns (e.g., 'add', 'delete', 'update', 'list', 'complete'). Menu design should be simple with numbered options for user selection.
**Feedback Messages**: Success messages must confirm operations with relevant details; error messages must be descriptive and actionable; informational messages should be concise and helpful.
**Input Prompts**: All prompts must be clear, indicate expected input format, and provide examples where helpful. Prompts must be consistent in style and terminology.
**Output Formatting**: Task lists must display in readable format showing ID, title, status, and description when applicable. Completed tasks should be visually distinguishable from pending tasks.
**Error Messages**: All error conditions must present user-friendly messages that explain what went wrong and suggest corrective actions. Error messages must not expose internal implementation details.

## Technical Constraints

**Language Requirements**: Python 3.13+ with standard library preferred over external dependencies.
**Storage Limitations**: In-memory only - no file I/O or database connections in Phase I.
**Architecture**: Synchronous operations only - no async/await patterns in Phase I.
**User Scope**: Single-user console application - multi-user considerations deferred to future phases.
**Dependency Management**: UV package manager for any required external packages; minimal dependencies encouraged.

## Data Integrity & Validation Rules

**Task Data Model**: Each task must have an ID, title (required), description (optional), and completion status. The ID must be unique and auto-generated. Title must be 1-200 characters; description has max 1000 characters.
**Validation Rules**: All user inputs must be validated before processing; empty titles are rejected; invalid IDs trigger appropriate error messages.
**Status Management**: Valid statuses are 'pending' and 'complete'; status transitions must be explicit and logged to console.
**ID Generation**: Sequential integer IDs starting from 1; no gaps in numbering after deletions.
**Data Consistency**: Operations must maintain referential integrity; deleting non-existent tasks must return clear error message.

## Documentation Standards

**README Requirements**: Setup instructions, feature list, usage examples, and evolution roadmap must be documented.
**CLAUDE.md Compliance**: All Claude Code interactions must follow established patterns and constraints.
**Specification Traceability**: Each code block must reference the corresponding spec section that mandated it.
**Inline Comments**: Complex logic requires explanatory comments; obvious code should remain uncommented.
**Commit Messages**: Follow conventional commits format linking to specifications or user stories.

## Forbidden Practices

**Manual Coding**: Direct code editing by humans is prohibited - all code must come from Claude Code via specifications.
**Premature Optimization**: Performance optimizations before functional completeness is achieved are forbidden.
**Magic Numbers**: Hard-coded values must be replaced with named constants.
**Global State Mutations**: Direct manipulation of global variables is prohibited; use encapsulated state management.
**Unclear Variable Names**: Variables must use descriptive names following Python conventions (snake_case).
**Copy-Paste Duplication**: Code reuse must happen through functions/modules, not copy-pasting.
**Skipping Validation**: All user inputs and operations must include appropriate validation and error handling.

## Development Workflow Standards

**Spec-Driven Loop**: Follow the sequence: Constitution → Specify → Clarify → Plan → Tasks → Implement → Validate.
**Human Approval Gates**: Critical checkpoints require human validation before proceeding to next phase.
**Git Practices**: Descriptive commit messages linking to specifications; feature branches for new functionality.
**Quality Assurance**: All code must map to specification sections; implementation must not exceed spec scope.
**Iteration Protocol**: When Claude Code generates incorrect output, refine specifications rather than manual fixes.

## Agent Behavior Rules

**Spec Compliance**: Claude Code agents must never implement features beyond specification scope.
**Clarification Protocol**: When requirements are ambiguous, agents must ask for clarification before proceeding.
**Task Atomicity**: Agents must complete one task before moving to the next; multi-task execution is prohibited.
**Validation Responsibility**: Agents must verify output against acceptance criteria before marking tasks complete.
**No Assumptions**: Agents must not infer requirements not explicitly stated in specifications.

## Success Criteria & Validation

**Functional Completeness**: All 5 basic features (Add, Delete, Update, View, Mark Complete) must work correctly without errors.
**Spec Traceability**: Every code block must map to a specification section with clear documentation.
**Code Quality Metrics**: Code must follow PEP 8, include appropriate type hints, and maintain functions under 50 lines.
**User Experience Baseline**: Console interface must provide clear prompts, error messages, and task display formatting.
**Validation Checks**: All inputs must be validated, all errors handled gracefully, and all operations confirmed to user.

## Governance

This constitution serves as the single source of truth for all development activities. All agents and contributors must comply with these principles. Amendments require formal approval and documentation of tradeoffs. Code reviews must verify constitution compliance. Specifications must trace to constitutional principles. The constitution guides the interpretation of all ambiguous requirements.

**Version**: 1.0.0 | **Ratified**: 2025-12-14 | **Last Amended**: 2025-12-14