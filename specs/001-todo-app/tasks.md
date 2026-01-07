---

description: "Task list template for feature implementation"
---

# Tasks: Todo Application

**Input**: Design documents from `/specs/001-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan
- [x] T002 [P] Initialize pyproject.toml with Python 3.13+ requirement
- [x] T003 [P] Create src directory with __init__.py files
- [x] T004 [P] Create tests directory with __init__.py files
- [x] T005 Create README.md with setup and usage instructions

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T006 Create Task dataclass in src/task.py with id, title, description, completed fields
- [x] T007 Create TaskManager class in src/task_manager.py with in-memory storage
- [x] T008 Implement TaskManager.add_task() method with sequential ID assignment
- [x] T009 Implement TaskManager.list_tasks() method
- [x] T010 Add validation for required fields in Task creation
- [x] T011 Create main.py with basic REPL loop structure

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Allow users to add new tasks with title and description, assigning unique sequential IDs

**Independent Test**: The application should allow a user to input a task title and description, assign it a unique sequential ID starting from 1, and store it in memory. The user should receive a confirmation message after adding the task.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T012 [P] [US1] Unit test for Task creation with required fields in tests/test_task.py
- [x] T013 [P] [US1] Unit test for TaskManager.add_task() functionality in tests/test_task_manager.py

### Implementation for User Story 1

- [x] T014 [US1] Implement console interface for adding tasks in src/main.py
- [x] T015 [US1] Add user input validation for task title in src/task_manager.py
- [x] T016 [US1] Add confirmation message after task creation in src/main.py
- [x] T017 [US1] Handle edge case for empty title input in src/task_manager.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View and List Tasks (Priority: P1)

**Goal**: Display all tasks with their ID, title, description, and completion status using visual indicators

**Independent Test**: The application should display all tasks with their ID, title, description, and completion status using visual indicators ([ ] for incomplete, [x] for complete).

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T018 [P] [US2] Unit test for TaskManager.list_tasks() output format in tests/test_task_manager.py
- [x] T019 [P] [US2] Unit test for status indicators in task display in tests/test_display.py

### Implementation for User Story 2

- [x] T020 [US2] Implement TaskManager.list_tasks() method to return all tasks
- [x] T021 [US2] Create console display function for tasks with status indicators in src/main.py
- [x] T022 [US2] Add visual indicators ([ ] for incomplete, [x] for complete) in src/main.py
- [x] T023 [US2] Handle case when no tasks exist in src/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 4 - Mark Tasks Complete/Incomplete (Priority: P1)

**Goal**: Allow users to toggle the completion status of tasks by ID

**Independent Test**: The application should allow a user to select a task by ID and toggle its completion status. The user should receive confirmation after changing the status.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [x] T024 [P] [US4] Unit test for TaskManager.toggle_task() functionality in tests/test_task_manager.py
- [x] T025 [P] [US4] Unit test for status change confirmation in tests/test_task_manager.py

### Implementation for User Story 4

- [x] T026 [US4] Implement TaskManager.toggle_task() method in src/task_manager.py
- [x] T027 [US4] Add console interface for toggling task status in src/main.py
- [x] T028 [US4] Add confirmation message after status change in src/main.py
- [x] T029 [US4] Handle invalid task ID input in src/task_manager.py

**Checkpoint**: At this point, User Stories 1, 2 AND 4 should all work independently

---

## Phase 6: User Story 3 - Update Task Details (Priority: P2)

**Goal**: Allow users to update the title or description of a task by ID

**Independent Test**: The application should allow a user to select a task by ID and modify its title and/or description. The user should receive confirmation after updating the task.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T030 [P] [US3] Unit test for TaskManager.update_task() functionality in tests/test_task_manager.py
- [x] T031 [P] [US3] Unit test for partial updates (title only or description only) in tests/test_task_manager.py

### Implementation for User Story 3

- [x] T032 [US3] Implement TaskManager.update_task() method in src/task_manager.py
- [x] T033 [US3] Add console interface for updating tasks in src/main.py
- [x] T034 [US3] Add confirmation message after task update in src/main.py
- [x] T035 [US3] Handle invalid task ID input in src/task_manager.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P2)

**Goal**: Allow users to delete tasks by ID

**Independent Test**: The application should allow a user to select a task by ID and remove it from the system. The user should receive confirmation after deletion.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [x] T036 [P] [US5] Unit test for TaskManager.delete_task() functionality in tests/test_task_manager.py
- [x] T037 [P] [US5] Unit test for ID reuse prevention after deletion in tests/test_task_manager.py

### Implementation for User Story 5

- [x] T038 [US5] Implement TaskManager.delete_task() method in src/task_manager.py
- [x] T039 [US5] Add console interface for deleting tasks in src/main.py
- [x] T040 [US5] Add confirmation message after task deletion in src/main.py
- [x] T041 [US5] Handle invalid task ID input in src/task_manager.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T042 [P] Add docstrings to all modules, classes and functions in src/
- [x] T043 [P] Add inline comments for non-obvious logic in src/
- [x] T044 [P] Update README.md with complete usage instructions
- [x] T045 [P] Add error handling for all user inputs in src/main.py
- [x] T046 [P] Add graceful error messages for invalid operations in src/task_manager.py
- [x] T047 [P] Run quickstart.md validation to ensure all features work together

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 3 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US4 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Task creation with required fields in tests/test_task.py"
Task: "Unit test for TaskManager.add_task() functionality in tests/test_task_manager.py"

# Launch implementation tasks:
Task: "Implement console interface for adding tasks in src/main.py"
Task: "Add user input validation for task title in src/task_manager.py"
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
4. Add User Story 4 → Test independently → Deploy/Demo
5. Add User Story 3 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 4
   - Developer D: User Story 3
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence