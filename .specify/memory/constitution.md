# Constitution

## Phase 1

### [PROJECT_NAME] Constitution
<!-- Example: Spec Constitution, TaskFlow Constitution, etc. -->

#### Core Principles

##### [PRINCIPLE_1_NAME]
<!-- Example: I. Library-First -->
[PRINCIPLE_1_DESCRIPTION]
<!-- Example: Every feature starts as a standalone library; Libraries must be self-contained, independently testable, documented; Clear purpose required - no organizational-only libraries -->

##### [PRINCIPLE_2_NAME]
<!-- Example: II. CLI Interface -->
[PRINCIPLE_2_DESCRIPTION]
<!-- Example: Every library exposes functionality via CLI; Text in/out protocol: stdin/args → stdout, errors → stderr; Support JSON + human-readable formats -->

##### [PRINCIPLE_3_NAME]
<!-- Example: III. Test-First (NON-NEGOTIABLE) -->
[PRINCIPLE_3_DESCRIPTION]
<!-- Example: TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced -->

##### [PRINCIPLE_4_NAME]
<!-- Example: IV. Integration Testing -->
[PRINCIPLE_4_DESCRIPTION]
<!-- Example: Focus areas requiring integration tests: New library contract tests, Contract changes, Inter-service communication, Shared schemas -->

##### [PRINCIPLE_5_NAME]
<!-- Example: V. Observability, VI. Versioning & Breaking Changes, VII. Simplicity -->
[PRINCIPLE_5_DESCRIPTION]
<!-- Example: Text I/O ensures debuggability; Structured logging required; Or: MAJOR.MINOR.BUILD format; Or: Start simple, YAGNI principles -->

##### [PRINCIPLE_6_NAME]
[PRINCIPLE__DESCRIPTION]

#### [SECTION_2_NAME]
<!-- Example: Additional Constraints, Security Requirements, Performance Standards, etc. -->
[SECTION_2_CONTENT]
<!-- Example: Technology stack requirements, compliance standards, deployment policies, etc. -->

#### [SECTION_3_NAME]
<!-- Example: Development Workflow, Review Process, Quality Gates, etc. -->
[SECTION_3_CONTENT]
<!-- Example: Code review requirements, testing gates, deployment approval process, etc. -->

#### Governance
<!-- Example: Constitution supersedes all other practices; Amendments require documentation, approval, migration plan -->
[GOVERNANCE_RULES]
<!-- Example: All PRs/reviews must verify compliance; Complexity must be justified; Use [GUIDANCE_FILE] for runtime development guidance -->

**Version**: [CONSTITUTION_VERSION] | **Ratified**: [RATIFICATION_DATE] | **Last Amended**: [LAST_AMENDED_DATE]
<!-- Example: Version: 2.1.1 | Ratified: 2025-06-13 | Last Amended: 2025-07-16 -->

---

## Phase 2

### API Todo Service Constitution

#### Vision
Build a RESTful API for Todo management using Spec-Driven Development.

#### Core Principles

##### I. Spec-Driven Development
Every feature MUST start with a complete specification before implementation begins. Specifications define requirements, constraints, success criteria, and testable acceptance scenarios. No implementation code is written without an approved spec that has been reviewed against the constitution.

##### II. Test-Driven Implementation
All endpoints MUST have comprehensive tests before implementation. Tests are written first and MUST fail initially (Red phase). Implementation follows to make tests pass (Green phase), with optional refactoring. All tests MUST pass before any code is considered complete.

##### III. Simple Architecture
Maintain clear separation of concerns with three main layers: models (data structures), API (endpoints and routing), and main (application entry point). No abstractions are introduced without a clear, demonstrable purpose. Components must remain small and focused on single responsibilities.

##### IV. In-Memory Simplicity
Use in-memory data storage only. No database, file persistence, or external storage systems. State management must be simple, explicit, and self-contained within the application lifecycle.

##### V. Clean API Design
Design RESTful endpoints with clear input/output contracts. All endpoints MUST be self-documenting via auto-generated documentation (Swagger UI and ReDoc). Error responses must be consistent with proper HTTP status codes and informative messages.

#### Technical Constraints

**Mandatory Technology Stack**:
- Python 3.9 or higher
- FastAPI framework for REST API
- Pydantic for data validation and models
- Standard library only (no additional dependencies beyond FastAPI/Pydantic)

**Explicitly Prohibited**:
- Database systems (SQL, NoSQL, ORM)
- Authentication/authorization systems
- External storage solutions
- Frontend/UI components (reserved for future phases)
- Deployment infrastructure

#### Quality Standards

**Code Quality**:
- All code MUST pass linting and formatting checks
- Function complexity MUST be kept low
- Comments MUST explain "why," not "what"
- No code duplication - extract common functionality

**API Quality**:
- All endpoints MUST return JSON responses
- HTTP status codes MUST be semantically correct
- Input validation MUST use Pydantic models
- Error responses MUST include human-readable messages

**Test Coverage**:
- Every endpoint MUST have at least one test
- Tests MUST cover happy paths and error cases
- Tests MUST be fast (in-memory, no external dependencies)

#### Governance

This constitution supersedes all development practices and technical decisions. Any deviation from these principles requires explicit documentation in an Architectural Decision Record (ADR) and team consensus.

**Amendment Process**:
1. Draft proposed changes with rationale
2. Review against project vision and constraints
3. Create/update ADR documenting the decision
4. Update constitution version using semantic versioning
5. Communicate changes to all stakeholders

**Compliance Verification**:
- All specifications MUST pass constitution review before implementation
- Code reviews MUST verify adherence to principles
- Test suites MUST validate all functional and non-functional requirements

**Complexity Justification**:
Any violation of simplicity or YAGNI principles requires documented justification in the plan's "Complexity Tracking" section. Alternative approaches that comply with the constitution MUST be evaluated and explicitly rejected with rationale.

**Version**: 1.0.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01
