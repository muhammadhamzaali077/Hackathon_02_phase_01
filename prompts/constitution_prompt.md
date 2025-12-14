# Constitution Prompt for Todo App Phase I

## Context
You are creating a constitution for **Phase I: Todo In-Memory Python Console App** as part of the Hackathon II project. This constitution will serve as the foundational document that defines the principles, constraints, and quality standards for the entire project lifecycle (Phases I-V).

## Project Overview
- **Project Name**: Evolution of Todo
- **Current Phase**: Phase I - In-Memory Python Console App
- **Future Phases**: Will evolve to Full-Stack Web (II), AI Chatbot (III), Kubernetes Deployment (IV-V)
- **Development Approach**: Spec-Driven Development using Claude Code and Spec-Kit Plus
- **Core Constraint**: No manual coding allowed - all code must be generated via Claude Code based on specifications

## Requirements for Phase I
**Basic Level Functionality:**
1. Add Task – Create new todo items
2. Delete Task – Remove tasks from the list
3. Update Task – Modify existing task details
4. View Task List – Display all tasks
5. Mark as Complete – Toggle task completion status

**Technology Stack:**
- Python 3.13+
- UV (package manager)
- Claude Code (AI coding assistant)
- Spec-Kit Plus (specification framework)
- WSL 2 for Windows users

## Constitution Sections to Define

Please create a comprehensive constitution that addresses the following areas:

### 1. Project Vision & Philosophy
- Define the overarching vision for the Todo app evolution
- Establish the philosophy around spec-driven development
- Articulate the role of AI agents in the development process
- Define what "success" means for this project

### 2. Architectural Principles
- **Simplicity First**: Phase I principles (in-memory, console-based)
- **Evolution-Ready**: How to design for future phases (web, AI, cloud)
- **Separation of Concerns**: Even in a simple console app
- **Data Structure Principles**: How tasks should be represented
- **State Management**: In-memory storage patterns

### 3. Development Workflow Standards
- **Spec-Driven Loop**: Constitution → Specify → Clarify → Plan → Tasks → Implement → Validate
- **No Manual Coding**: All code must be Claude Code-generated from specs
- **Iteration Protocol**: How to refine specs when Claude generates incorrect output
- **Checkpoint Requirements**: Human approval gates between phases
- **Version Control**: Git commit practices and branch strategy

### 4. Code Quality Standards
- **Python Style Guide**: PEP 8 compliance, type hints, docstrings
- **Clean Code Principles**: Function size limits, naming conventions, DRY principle
- **Error Handling**: Exception handling patterns for console apps
- **Input Validation**: User input sanitization and validation rules
- **Testing Requirements**: Unit test coverage expectations (if applicable)

### 5. User Experience Principles (Console UI)
- **CLI Interaction Patterns**: Command structure and menu design
- **Feedback Messages**: Success, error, and informational message standards
- **Input Prompts**: Clear and consistent prompt formatting
- **Output Formatting**: Readable task list display format
- **Error Messages**: User-friendly error communication

### 6. Data Integrity & Validation Rules
- **Task Data Model**: Required vs optional fields
- **Validation Rules**: Title length limits, description constraints
- **Status Management**: Valid task states and transitions
- **ID Generation**: Task ID assignment strategy
- **Data Consistency**: Rules to maintain data integrity

### 7. Technical Constraints
- **In-Memory Only**: No database or file persistence in Phase I
- **Single-User**: No multi-user considerations needed yet
- **Synchronous Operations**: No async/await in Phase I
- **Standard Library First**: Minimize external dependencies
- **Python Version**: Must work on Python 3.13+

### 8. Evolution Considerations (Future Phases)
- **Anticipate Web Migration**: Code structure that facilitates Phase II conversion
- **Database-Ready Data Model**: Design task structure for future SQLModel
- **API-Friendly Functions**: Console functions that can become REST endpoints
- **Stateless Patterns**: Prepare for AI agent integration in Phase III
- **Cloud-Native Thinking**: Consider eventual Kubernetes deployment

### 9. Documentation Standards
- **README Requirements**: Setup instructions, feature list, usage examples
- **CLAUDE.md**: Claude Code instruction format and content
- **Spec History**: Naming and organization of specification files
- **Code Comments**: Inline documentation requirements
- **Change Log**: How to document iterations and refinements

### 10. Forbidden Practices
List practices that are explicitly prohibited:
- Manual coding (except by Claude Code)
- Premature optimization
- Magic numbers in code
- Global state mutations
- Unclear variable names
- Copy-paste duplication
- Skipping validation steps
- [Add more project-specific anti-patterns]

### 11. Success Criteria & Validation
- **Functional Completeness**: All 5 basic features working correctly
- **Spec Traceability**: Every code block maps to a spec section
- **Code Quality Metrics**: What defines "clean" in this project
- **User Experience Baseline**: Minimum acceptable UX standards
- **Submission Requirements**: GitHub repo structure, demo video quality

### 12. Agent Behavior Rules
- **Spec Compliance**: Agents must never code beyond the spec
- **Clarification Protocol**: When and how agents should request clarification
- **Iteration Limits**: Maximum attempts before human intervention
- **Task Atomicity**: Agents must work on one task at a time
- **Validation Responsibility**: Agent must verify against acceptance criteria

## Output Format Instructions

Please structure the constitution as a markdown document with:

1. **Executive Summary** (2-3 paragraphs)
2. **Numbered Sections** for each principle area
3. **Subsections** with specific, actionable rules
4. **Examples** where helpful (DO/DON'T comparisons)
5. **Cross-references** to Spec-Kit workflow phases
6. **Clear Hierarchy**: Use headers (##, ###, ####) appropriately

## Tone and Style

- **Authoritative but Clear**: This is law, but must be understandable
- **Specific, Not Generic**: Avoid vague principles like "write good code"
- **Action-Oriented**: Focus on what developers/agents MUST DO or MUST NOT DO
- **Concise**: Each rule should be 1-3 sentences maximum
- **Scannable**: Use bullet points, bold text, and white space effectively

## Constitution Validation Checklist

Before finalizing, ensure the constitution:
- [ ] Covers all 5 basic features explicitly
- [ ] Defines Python-specific quality standards
- [ ] Addresses spec-driven development workflow
- [ ] Provides clear guidance for Claude Code interaction
- [ ] Anticipates evolution to future phases
- [ ] Includes measurable success criteria
- [ ] Prohibits common anti-patterns
- [ ] Defines agent behavior boundaries
- [ ] Contains no contradictory rules
- [ ] Is specific enough to resolve ambiguity

## Key Principles to Emphasize

1. **Specifications are First-Class Artifacts**: Specs are not throwaway docs
2. **Code Serves Specifications**: Implementation follows spec, not vice versa
3. **Intelligence Accumulation**: Both horizontal (docs) and vertical (agent skills)
4. **Checkpoint-Driven Execution**: Humans approve, agents execute
5. **Evolution by Design**: Phase I must enable Phase II-V without rewrite

## Generation Instructions

Now, using the above guidance, generate a **comprehensive, specific, and actionable constitution** for the Todo App Phase I that will:
- Guide the specification writing process
- Constrain Claude Code's implementation choices
- Define quality standards for evaluation
- Serve as the "single source of truth" for all agents
- Enable smooth evolution through all five phases

The constitution should be approximately **800-1200 words** and serve as the foundational governance document for the entire hackathon project.

---

**Remember**: A good constitution is both **prescriptive** (what must be done) and **proscriptive** (what must not be done). It should resolve ambiguity, not create it.