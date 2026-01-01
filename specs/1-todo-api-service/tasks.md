---

description: "Task list for feature implementation"
---

# Tasks: Todo API Service

**Input**: Design documents from `/specs/1-todo-api-service/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are REQUIRED per constitution principle II (Test-Driven Implementation)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below match plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan (src/models/, src/api/, src/main.py, tests/)
- [ ] T002 Initialize Python project with FastAPI and Uvicorn dependencies
- [ ] T003 [P] Configure pytest for testing in tests/conftest.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 [P] Create Task model with Pydantic validation in src/models/task.py
- [ ] T005 [P] Implement in-memory task storage in src/api/dependencies.py
- [ ] T006 [P] Setup FastAPI application structure in src/main.py with /docs endpoint enabled
- [ ] T007 [P] Configure error handling with descriptive messages in src/api/dependencies.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create and List Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can add new tasks and view all tasks in their todo list

**Independent Test**: Can be fully tested by creating tasks via POST and retrieving them via GET. Verify tasks are created with correct IDs and completion status defaults to false.

### Tests for User Story 1 (REQUIRED - TDD approach) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T008 [P] [US1] Contract test for POST /tasks endpoint in tests/test_tasks.py
- [ ] T009 [P] [US1] Contract test for GET /tasks endpoint in tests/test_tasks.py
- [ ] T010 [P] [US1] Integration test for create and list task journey in tests/test_tasks.py

### Implementation for User Story 1

- [ ] T011 [P] [US1] Implement POST /tasks endpoint in src/api/tasks.py (depends on T004, T005, T006, T007)
- [ ] T012 [P] [US1] Implement GET /tasks endpoint in src/api/tasks.py (depends on T004, T005, T006)
- [ ] T013 [US1] Add input validation for non-empty titles in POST /tasks endpoint
- [ ] T014 [US1] Add error handling for 422 validation errors in POST /tasks endpoint

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Update Task Title (Priority: P2)

**Goal**: Users can modify title of an existing task to fix typos or change task description

**Independent Test**: Can be fully tested by creating a task, then updating its title, and verifying change persists. Task ID should remain unchanged.

### Tests for User Story 2 (REQUIRED - TDD approach) ⚠️

- [ ] T015 [P] [US2] Contract test for PUT /tasks/{id} endpoint in tests/test_tasks.py
- [ ] T016 [P] [US2] Integration test for update task journey in tests/test_tasks.py

### Implementation for User Story 2

- [ ] T017 [P] [US2] Implement PUT /tasks/{id} endpoint in src/api/tasks.py (depends on T004, T005, T006, T007)
- [ ] T018 [US2] Add input validation for non-empty titles in PUT /tasks endpoint
- [ ] T019 [US2] Add 404 error handling for non-existent task IDs in PUT /tasks endpoint

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Toggle Task Completion (Priority: P3)

**Goal**: Users can mark tasks as completed or uncompleted to track their progress

**Independent Test**: Can be fully tested by creating a task, toggling its completion status from false to true and back to false, and verifying status changes.

### Tests for User Story 3 (REQUIRED - TDD approach) ⚠️

- [ ] T020 [P] [US3] Contract test for PATCH /tasks/{id}/toggle endpoint in tests/test_tasks.py
- [ ] T021 [P] [US3] Integration test for toggle completion journey in tests/test_tasks.py

### Implementation for User Story 3

- [ ] T022 [P] [US3] Implement PATCH /tasks/{id}/toggle endpoint in src/api/tasks.py (depends on T004, T005, T006, T007)
- [ ] T023 [US3] Add 404 error handling for non-existent task IDs in PATCH /tasks/{id}/toggle endpoint

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P4)

**Goal**: Users can remove tasks from their list that are no longer needed or completed

**Independent Test**: Can be fully tested by creating tasks, deleting one, and verifying it no longer appears in task list.

### Tests for User Story 4 (REQUIRED - TDD approach) ⚠️

- [ ] T024 [P] [US4] Contract test for DELETE /tasks/{id} endpoint in tests/test_tasks.py
- [ ] T025 [P] [US4] Integration test for delete task journey in tests/test_tasks.py

### Implementation for User Story 4

- [ ] T026 [P] [US4] Implement DELETE /tasks/{id} endpoint in src/api/tasks.py (depends on T004, T005, T006, T007)
- [ ] T027 [US4] Add 404 error handling for non-existent task IDs in DELETE /tasks endpoint

**Checkpoint**: At this point, all 4 user stories should be independently functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T028 [P] Verify API documentation is accessible at /docs endpoint
- [ ] T029 [P] Verify OpenAPI schema is accessible at /openapi.json endpoint
- [ ] T030 [P] Run all tests with pytest to ensure 100% pass rate
- [ ] T031 Run quickstart.md validation to verify setup and testing instructions

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Polish (Phase 7)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable

### Within Each User Story

- Tests (REQUIRED) MUST be written and FAIL before implementation (Red phase)
- Models (from Foundational) before services/endpoints
- Services/endpoints before integration tests
- Core implementation before Green phase verification
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel (T001, T002, T003)
- All Foundational tasks marked [P] can run in parallel (T004, T005, T006, T007)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members
- Phase 7 polish tasks marked [P] can run in parallel

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (TDD - Red phase):
Task: "Contract test for POST /tasks endpoint in tests/test_tasks.py"
Task: "Contract test for GET /tasks endpoint in tests/test_tasks.py"
Task: "Integration test for create and list task journey in tests/test_tasks.py"

# These tests MUST FAIL before implementation begins
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability (US1-US4)
- Each user story should be independently completable and testable
- Verify tests fail before implementing (Red phase per constitution)
- Implementation follows to make tests pass (Green phase)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- Tests are REQUIRED per constitution principle II (Test-Driven Implementation)
- Follow Red-Green-Refactor cycle as per constitution principle II
