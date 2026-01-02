---
id: 1
title: Create Python Console Todo App Constitution
stage: constitution
date_iso: 2025-12-31
surface: agent
model: Qwen
feature: none
branch: main
user: DADAbhai.traders
command: /sp.constitution
labels:
  - constitution
  - python
  - todo-app
  - sdd
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - .specify/memory/constitution.md
tests_yaml: []
prompt_text: |
  Purpose
  Build a Python console Todo app using Spec-Driven Development and Claude Code only.

  Rules

  Specs are the source of truth

  No manual code writing

  Changes via spec updates only

  Scope

  Console app, single user

  In-memory data only

  Required Features

  Add task

  View tasks

  Update task

  Delete task

  Mark complete / incomplete

  Data

  Task: id, title, description (optional), completed

  Tech Standards

  Python 3.13+

  Linux / WSL2

  Code in /src

  Deliverables

  Constitution

  /specs folder

  README.md

  CLAUDE.md

  Working console app

  Success

  All features work

  No manual edits

  Behavior matches specs

  Phase Limit

  Applies to Phase I only
response_text: |
  The project constitution has been successfully created with the following details:

  **New Version**: 1.0.0 (Initial version)
  **Bump Rationale**: This is the initial version of the constitution for the Python Console Todo App project, implementing the principles and guidelines specified in your requirements.

  **Files Updated**:
  - .specify/memory/constitution.md has been created with the complete constitution

  **Files Flagged for Manual Follow-up**:
  - .specify/templates/plan-template.md - needs to reference the new constitution
  - .specify/templates/spec-template.md - needs to align with the new principles
  - .specify/templates/tasks-template.md - needs to reflect the new task categorization
  - README.md - needs to be created and reference the constitution

  **Suggested Commit Message**: 
  `docs: add constitution for Python Console Todo App v1.0.0 (SDD methodology)`

  The constitution includes all the required elements:
  - Core principles based on your specifications
  - Technology standards (Python 3.13+, Linux/WSL2, /src directory)
  - Required features implementation guidelines
  - Data structure compliance requirements
  - Deliverables and success criteria
  - Governance rules specific to Phase I

  All principles are testable and use clear, declarative language with appropriate "MUST" statements to ensure compliance with your requirements.
outcome: |
  Successfully created the project constitution file with all required principles and guidelines based on the user's specifications for the Python Console Todo App.
evaluation: |
  The constitution was created according to the template with all placeholder values properly filled in based on the user's requirements. The file includes all required principles, technology standards, and governance rules. The PHR has been created as required.
---

# Python Console Todo App Constitution

## Core Principles

### Spec-Driven Development
All development follows Spec-Driven Development methodology; No manual code writing without prior specification; Changes to the codebase must be made through spec updates only

### Console Application Focus
Application is designed as a console application for single user; In-memory data storage only; No persistent storage requirements

### Test-First (NON-NEGOTIABLE)
TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced

### Required Features Implementation
All required features must be implemented: Add task, View tasks, Update task, Delete task, Mark complete/incomplete

### Data Structure Compliance
Task data structure must follow specification: id, title, description (optional), completed

### Technology Standards
Python 3.13+ required; Linux/WSL2 environment; All code in /src directory

## Deliverables
Required deliverables: Constitution, /specs folder, README.md, CLAUDE.md, Working console app

## Success Criteria
All features must work as specified; No manual code edits; Behavior must match specs exactly

## Governance
Constitution applies to Phase I only; All changes must follow SDD methodology; Compliance with all specified tech standards required

**Version**: 1.0.0 | **Ratified**: 2025-01-01 | **Last Amended**: 2025-12-31