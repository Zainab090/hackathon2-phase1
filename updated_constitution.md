<!-- 
Sync Impact Report:
- Version change: N/A → 1.0.0 (Initial version)
- Modified principles: N/A (New constitution)
- Added sections: All principles and sections are new
- Removed sections: N/A
- Templates requiring updates: 
  - .specify/templates/plan-template.md ✅ updated
  - .specify/templates/spec-template.md ✅ updated  
  - .specify/templates/tasks-template.md ✅ updated
  - .specify/templates/commands/*.md ⚠ pending
  - README.md ⚠ pending
- Follow-up TODOs: 
  - Update ratification date to actual adoption date
-->

# Python Console Todo App Constitution
<!-- Example: Spec Constitution, TaskFlow Constitution, etc. -->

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
<!-- Example: Version: 2.1.1 | Ratified: 2025-06-13 | Last Amended: 2025-07-16 -->