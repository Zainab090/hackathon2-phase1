---

description: "Task list for Python Console Todo App implementation"
---

# Tasks: Console Todo App

**Input**: Design documents from `/specs/001-console-todo-app/`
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

<!--
  ============================================================================
  IMPORTANT: The tasks below are ACTUAL TASKS for the Python Console Todo App implementation.

  Tasks are organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan with src/, tests/, and docs/ directories
- [X] T002 Initialize Python 3.13+ project with basic configuration files
- [X] T003 [P] Configure pytest testing framework in project
- [X] T004 [P] Create basic README.md with project overview

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T005 Create Task model in src/models/task.py with id, title, description, completed fields
- [X] T006 Create TaskList model in src/models/task_list.py with in-memory storage and operations (Add, Read, Update, Delete, Toggle)
- [X] T007 [P] Implement validation functions for task fields in src/models/validation.py
- [X] T008 [P] Create error handling utilities in src/utils/error_handler.py
- [X] T009 Create main application structure in src/main.py with basic menu loop

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list via the console application with auto-generated ID and default completion status

**Independent Test**: Can be fully tested by running the app, selecting the add task option, entering a title and description, and verifying that the task appears in the list with the correct details.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T010 [P] [US1] Unit test for Task creation with validation in tests/unit/test_task.py
- [X] T011 [P] [US1] Integration test for adding task functionality in tests/integration/test_add_task.py

### Implementation for User Story 1

- [X] T012 [P] [US1] Implement add_task method in TaskList model in src/models/task_list.py
- [X] T013 [US1] Create add_task service function in src/services/task_service.py
- [X] T014 [US1] Implement add task menu option in src/cli/menu.py
- [X] T015 [US1] Add input validation for task creation in src/cli/input_handler.py
- [X] T016 [US1] Add success/error messaging for task creation in src/cli/message_handler.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P2)

**Goal**: Enable users to see all tasks in their todo list with ID, title, description, and completion status in a clear, readable format

**Independent Test**: Can be fully tested by adding some tasks and then selecting the view tasks option to verify all tasks are displayed correctly with their details.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [X] T017 [P] [US2] Unit test for viewing all tasks in tests/unit/test_task_list.py
- [ ] T018 [P] [US2] Integration test for viewing all tasks functionality in tests/integration/test_view_tasks.py

### Implementation for User Story 2

- [X] T019 [P] [US2] Implement get_all_tasks method in TaskList model in src/models/task_list.py
- [X] T020 [US2] Create get_all_tasks service function in src/services/task_service.py
- [X] T021 [US2] Implement view all tasks menu option in src/cli/menu.py
- [X] T022 [US2] Add task display formatting in src/cli/display_formatter.py
- [X] T023 [US2] Add success/error messaging for viewing tasks in src/cli/message_handler.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task by ID (Priority: P3)

**Goal**: Enable users to modify an existing task by its ID with new title and/or description

**Independent Test**: Can be fully tested by adding a task, then updating it by its ID with new information, and verifying the changes are reflected when viewing the task.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [X] T024 [P] [US3] Unit test for updating task by ID in tests/unit/test_task_list.py
- [ ] T025 [P] [US3] Integration test for updating task functionality in tests/integration/test_update_task.py

### Implementation for User Story 3

- [X] T026 [P] [US3] Implement update_task method in TaskList model in src/models/task_list.py
- [X] T027 [US3] Create update_task service function in src/services/task_service.py
- [X] T028 [US3] Implement update task menu option in src/cli/menu.py
- [X] T029 [US3] Add input validation for task updates in src/cli/input_handler.py
- [X] T030 [US3] Add success/error messaging for task updates in src/cli/message_handler.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Task by ID (Priority: P4)

**Goal**: Enable users to remove a task from their todo list by its ID

**Independent Test**: Can be fully tested by adding tasks, deleting one by its ID, and verifying it no longer appears when viewing all tasks.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [X] T031 [P] [US4] Unit test for deleting task by ID in tests/unit/test_task_list.py
- [ ] T032 [P] [US4] Integration test for deleting task functionality in tests/integration/test_delete_task.py

### Implementation for User Story 4

- [X] T033 [P] [US4] Implement delete_task method in TaskList model in src/models/task_list.py
- [X] T034 [US4] Create delete_task service function in src/services/task_service.py
- [X] T035 [US4] Implement delete task menu option in src/cli/menu.py
- [X] T036 [US4] Add input validation for task deletion in src/cli/input_handler.py
- [X] T037 [US4] Add success/error messaging for task deletion in src/cli/message_handler.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Toggle Task Completion (Priority: P5)

**Goal**: Enable users to mark a task as complete or incomplete by its ID

**Independent Test**: Can be fully tested by adding a task, toggling its completion status, and verifying the change when viewing the task.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [X] T038 [P] [US5] Unit test for toggling task completion by ID in tests/unit/test_task_list.py
- [ ] T039 [P] [US5] Integration test for toggling task completion functionality in tests/integration/test_toggle_completion.py

### Implementation for User Story 5

- [X] T040 [P] [US5] Implement toggle_completion method in TaskList model in src/models/task_list.py
- [X] T041 [US5] Create toggle_completion service function in src/services/task_service.py
- [X] T042 [US5] Implement toggle completion menu option in src/cli/menu.py
- [X] T043 [US5] Add input validation for toggling completion in src/cli/input_handler.py
- [X] T044 [US5] Add success/error messaging for toggling completion in src/cli/message_handler.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T045 [P] Documentation updates in docs/
- [ ] T046 Code cleanup and refactoring
- [ ] T047 Performance optimization across all stories
- [X] T048 [P] Additional unit tests in tests/unit/
- [ ] T049 Error handling improvements across all features
- [ ] T050 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - No dependencies on other stories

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
Task: "Unit test for Task creation with validation in tests/unit/test_task.py"
Task: "Integration test for adding task functionality in tests/integration/test_add_task.py"

# Launch all models for User Story 1 together:
Task: "Implement add_task method in TaskList model in src/models/task_list.py"
Task: "Create add_task service function in src/services/task_service.py"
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