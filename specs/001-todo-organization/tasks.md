---

description: "Task list template for feature implementation"
---

# Tasks: Todo Organization Features

**Input**: Design documents from `/specs/001-todo-organization/`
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

- [x] T001 Verify existing project structure and files from basic level
- [x] T002 [P] Update pyproject.toml with any new requirements if needed
- [x] T003 [P] Update README.md skeleton with new feature placeholders

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T004 Extend Task dataclass in src/task.py with priority and tags fields
- [x] T005 Update Task validation to include priority and tags constraints
- [x] T006 Enhance TaskManager.add_task() method to accept priority and tags
- [x] T007 Enhance TaskManager.update_task() method to handle priority and tags
- [x] T008 Update TaskManager.list_tasks() to return tasks with priority and tags
- [x] T009 Update main.py display functions to show priority and tags

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Assign Priorities to Tasks (Priority: P1) 🎯 MVP

**Goal**: Allow users to assign priority levels (high, medium, low) to tasks with medium as default

**Independent Test**: The application should allow a user to assign a priority level (high, medium, or low) when adding a task or updating an existing task. The default priority should be medium. The priority should be displayed when viewing tasks.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T010 [P] [US1] Unit test for Task creation with priority in tests/test_task.py
- [x] T011 [P] [US1] Unit test for TaskManager.add_task() with priority in tests/test_task_manager.py
- [x] T012 [P] [US1] Unit test for TaskManager.update_task() with priority in tests/test_task_manager.py

### Implementation for User Story 1

- [x] T013 [US1] Update console interface for adding tasks to include priority input in src/main.py
- [x] T014 [US1] Update console interface for updating tasks to include priority input in src/main.py
- [x] T015 [US1] Add validation for priority values (high/medium/low) in src/task_manager.py
- [x] T016 [US1] Ensure default priority is medium when not specified in src/task_manager.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Tag Tasks with Categories (Priority: P1)

**Goal**: Allow users to assign multiple tags to tasks during add/update operations

**Independent Test**: The application should allow a user to assign multiple tags to a task when adding or updating it. Tags should be displayed when viewing tasks and should support filtering.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T017 [P] [US2] Unit test for Task creation with tags in tests/test_task.py
- [x] T018 [P] [US2] Unit test for TaskManager.add_task() with tags in tests/test_task_manager.py
- [x] T019 [P] [US2] Unit test for TaskManager.update_task() with tags in tests/test_task_manager.py

### Implementation for User Story 2

- [x] T020 [US2] Update console interface for adding tasks to include tags input in src/main.py
- [x] T021 [US2] Update console interface for updating tasks to include tags input in src/main.py
- [x] T022 [US2] Add validation for tags (no duplicates per task) in src/task_manager.py
- [x] T023 [US2] Update display function to show tags in task listing in src/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Search Tasks by Keyword (Priority: P1)

**Goal**: Allow users to search for tasks by keyword in title or description (case-insensitive)

**Independent Test**: The application should allow a user to enter a keyword and return all tasks that contain the keyword in either the title or description (case-insensitive).

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T024 [P] [US3] Unit test for TaskManager.search_tasks() functionality in tests/test_task_manager.py
- [x] T025 [P] [US3] Unit test for case-insensitive search in tests/test_task_manager.py

### Implementation for User Story 3

- [x] T026 [US3] Implement TaskManager.search_tasks() method in src/task_manager.py
- [x] T027 [US3] Add console interface for searching tasks in src/main.py
- [x] T028 [US3] Add search option to main menu in src/main.py
- [x] T029 [US3] Handle case when no search results found in src/main.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Filter Tasks by Criteria (Priority: P2)

**Goal**: Allow users to filter tasks by completion status, priority level, or specific tag

**Independent Test**: The application should allow a user to filter tasks by completion status (complete/incomplete), priority level (high/medium/low), or specific tag. The filtered results should be displayed clearly.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [x] T030 [P] [US4] Unit test for TaskManager.filter_tasks() by status in tests/test_task_manager.py
- [x] T031 [P] [US4] Unit test for TaskManager.filter_tasks() by priority in tests/test_task_manager.py
- [x] T032 [P] [US4] Unit test for TaskManager.filter_tasks() by tag in tests/test_task_manager.py

### Implementation for User Story 4

- [x] T033 [US4] Implement TaskManager.filter_tasks() method in src/task_manager.py
- [x] T034 [US4] Add console interface for filtering tasks in src/main.py
- [x] T035 [US4] Add filter option to main menu in src/main.py
- [x] T036 [US4] Handle case when no filter results found in src/main.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Sort Tasks by Various Criteria (Priority: P2)

**Goal**: Allow users to sort tasks by priority, title alphabetically, or creation order

**Independent Test**: The application should allow a user to sort tasks by priority (high → medium → low), title alphabetically, or creation order. The sorted results should be displayed clearly.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [x] T037 [P] [US5] Unit test for TaskManager.sort_tasks() by priority in tests/test_task_manager.py
- [x] T038 [P] [US5] Unit test for TaskManager.sort_tasks() by title in tests/test_task_manager.py
- [x] T039 [P] [US5] Unit test for TaskManager.sort_tasks() by creation order in tests/test_task_manager.py

### Implementation for User Story 5

- [x] T040 [US5] Implement TaskManager.sort_tasks() method in src/task_manager.py
- [x] T041 [US5] Add console interface for sorting tasks in src/main.py
- [x] T042 [US5] Add sort option to main menu in src/main.py
- [x] T043 [US5] Implement priority sorting logic (high → medium → low) in src/task_manager.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T044 [P] Update README.md with complete usage instructions for new features
- [x] T045 [P] Add docstrings to new methods and classes in src/
- [x] T046 [P] Add inline comments for non-obvious logic in src/
- [x] T047 [P] Update display formatting to clearly show priority, tags, and status indicators in src/main.py
- [x] T048 [P] Add error handling for all new user inputs in src/main.py
- [x] T049 [P] Add graceful error messages for invalid operations in src/task_manager.py
- [x] T050 [P] Run quickstart.md validation to ensure all features work together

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
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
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
Task: "Unit test for Task creation with priority in tests/test_task.py"
Task: "Unit test for TaskManager.add_task() with priority in tests/test_task_manager.py"
Task: "Unit test for TaskManager.update_task() with priority in tests/test_task_manager.py"

# Launch implementation tasks:
Task: "Update console interface for adding tasks to include priority input in src/main.py"
Task: "Update console interface for updating tasks to include priority input in src/main.py"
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
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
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