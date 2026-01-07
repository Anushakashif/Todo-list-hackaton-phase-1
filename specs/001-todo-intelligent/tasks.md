---

description: "Task list template for feature implementation"
---

# Tasks: Todo Intelligent Features

**Input**: Design documents from `/specs/001-todo-intelligent/`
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

- [x] T001 Verify existing project structure and files from basic/intermediate levels
- [x] T002 [P] Update pyproject.toml with any new requirements if needed
- [x] T003 [P] Update README.md skeleton with new feature placeholders

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T004 Extend Task dataclass in src/task.py with due_datetime and recurrence fields
- [x] T005 Update Task validation to include due_datetime and recurrence constraints
- [x] T006 Enhance TaskManager.add_task() method to accept due_datetime and recurrence
- [x] T007 Enhance TaskManager.update_task() method to handle due_datetime and recurrence
- [x] T008 Implement calculate_next_due_date() method in src/task_manager.py
- [x] T009 Implement auto_reschedule_task() method in src/task_manager.py
- [x] T010 Implement get_overdue_tasks() method in src/task_manager.py
- [x] T011 Implement get_upcoming_tasks() method in src/task_manager.py
- [x] T012 Update main.py display functions to show due date/time and recurrence indicators

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Set Due Dates for Tasks (Priority: P1) 🎯 MVP

**Goal**: Allow users to optionally set due dates and times for tasks and display them appropriately

**Independent Test**: The application should allow a user to optionally set a due date (YYYY-MM-DD) and due time (HH:MM) when adding or updating a task. The due date/time should be displayed when viewing tasks, and overdue tasks should be highlighted.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T013 [P] [US1] Unit test for Task creation with due_datetime in tests/test_task.py
- [x] T014 [P] [US1] Unit test for TaskManager.add_task() with due_datetime in tests/test_task_manager.py
- [x] T015 [P] [US1] Unit test for TaskManager.update_task() with due_datetime in tests/test_task_manager.py

### Implementation for User Story 1

- [x] T016 [US1] Update console interface for adding tasks to include due date/time input in src/main.py
- [x] T017 [US1] Update console interface for updating tasks to include due date/time input in src/main.py
- [x] T018 [US1] Add validation for due date/time format (YYYY-MM-DD, HH:MM) in src/task_manager.py
- [x] T019 [US1] Implement overdue detection logic in src/task_manager.py
- [x] T020 [US1] Update display function to show due date/time and overdue status in src/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Mark Tasks as Recurring (Priority: P1)

**Goal**: Allow users to mark tasks as recurring (daily, weekly, monthly, yearly) with visual indicators

**Independent Test**: The application should allow a user to mark a task as recurring with one of: daily, weekly, monthly, or yearly. When a recurring task is marked complete, the app should automatically create a new instance with the next calculated due date.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T021 [P] [US2] Unit test for Task creation with recurrence in tests/test_task.py
- [x] T022 [P] [US2] Unit test for TaskManager.add_task() with recurrence in tests/test_task_manager.py
- [x] T023 [P] [US2] Unit test for TaskManager.update_task() with recurrence in tests/test_task_manager.py

### Implementation for User Story 2

- [x] T024 [US2] Update console interface for adding tasks to include recurrence input in src/main.py
- [x] T025 [US2] Update console interface for updating tasks to include recurrence input in src/main.py
- [x] T026 [US2] Add validation for recurrence values (daily/weekly/monthly/yearly) in src/task_manager.py
- [x] T027 [US2] Update display function to show recurrence indicators in task listing in src/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Auto-Reschedule Recurring Tasks (Priority: P1)

**Goal**: Automatically create the next instance of a recurring task when it's completed

**Independent Test**: When a recurring task is marked complete, the application should automatically create a new instance with the next calculated due date based on the recurrence rule, keeping the original title, description, priority, and tags.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T028 [P] [US3] Unit test for TaskManager.calculate_next_due_date() functionality in tests/test_task_manager.py
- [x] T029 [P] [US3] Unit test for TaskManager.auto_reschedule_task() functionality in tests/test_task_manager.py
- [x] T030 [P] [US3] Unit test for recurrence chain creation in tests/test_task_manager.py

### Implementation for User Story 3

- [x] T031 [US3] Enhance toggle_task() method to handle recurring tasks in src/task_manager.py
- [x] T032 [US3] Implement recurrence calculation logic for each interval type in src/task_manager.py
- [x] T033 [US3] Handle edge cases in recurrence calculation (e.g., February 30th) in src/task_manager.py
- [x] T034 [US3] Preserve original task properties when auto-creating new instances in src/task_manager.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Enhanced Task Display (Priority: P2)

**Goal**: Show clear visual indicators for due dates, overdue status, and recurrence

**Independent Test**: The application should display due dates/times, highlight overdue tasks, show upcoming due status, and indicate recurring tasks with clear visual markers.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [x] T035 [P] [US4] Unit test for TaskManager.get_overdue_tasks() functionality in tests/test_task_manager.py
- [x] T036 [P] [US4] Unit test for TaskManager.get_upcoming_tasks() functionality in tests/test_task_manager.py
- [x] T037 [P] [US4] Unit test for relative time display in tests/test_task_manager.py

### Implementation for User Story 4

- [x] T038 [US4] Implement get_overdue_tasks() method in src/task_manager.py
- [x] T039 [US4] Implement get_upcoming_tasks() method in src/task_manager.py
- [x] T040 [US4] Implement relative time display (today, tomorrow, in X days) in src/main.py
- [x] T041 [US4] Update display formatting to clearly show due info and status indicators in src/main.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Integrate Time Features with Existing Operations (Priority: P2)

**Goal**: Ensure time-aware features work seamlessly with existing search, filter, and sort operations

**Independent Test**: The application should allow users to search, filter, and sort tasks that have due dates and recurrence rules just as they could with basic and intermediate features.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T042 [P] [US5] Unit test for search functionality with due dates in tests/test_task_manager.py
- [ ] T043 [P] [US5] Unit test for filter functionality with due status in tests/test_task_manager.py
- [ ] T044 [P] [US5] Unit test for sort functionality with due dates in tests/test_task_manager.py

### Implementation for User Story 5

- [ ] T045 [US5] Update search_tasks() method to work with due dates in src/task_manager.py
- [ ] T046 [US5] Update filter_tasks() method to support due status filtering in src/task_manager.py
- [ ] T047 [US5] Update sort_tasks() method to support sorting by due date in src/task_manager.py
- [ ] T048 [US5] Handle edge cases in integrated operations in src/task_manager.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T049 [P] Update README.md with complete usage instructions for new features
- [ ] T050 [P] Add docstrings to new methods and classes in src/
- [ ] T051 [P] Add inline comments for non-obvious logic in src/
- [ ] T052 [P] Update display formatting to clearly show all new indicators in src/main.py
- [ ] T053 [P] Add error handling for all new user inputs in src/main.py
- [ ] T054 [P] Add graceful error messages for invalid operations in src/task_manager.py
- [ ] T055 [P] Run quickstart.md validation to ensure all features work together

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
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Depends on US2 (needs recurrence functionality)
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - Integrates with all previous stories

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
Task: "Unit test for Task creation with due_datetime in tests/test_task.py"
Task: "Unit test for TaskManager.add_task() with due_datetime in tests/test_task_manager.py"
Task: "Unit test for TaskManager.update_task() with due_datetime in tests/test_task_manager.py"

# Launch implementation tasks:
Task: "Update console interface for adding tasks to include due date/time input in src/main.py"
Task: "Update console interface for updating tasks to include due date/time input in src/main.py"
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