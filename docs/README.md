# Console Todo App - Documentation

## Overview

This is a simple console-based todo application built with Python. The application allows users to manage their tasks through a menu-driven interface.

## Features

- Add new tasks with titles and optional descriptions
- View all tasks with their completion status
- Update existing tasks
- Delete tasks
- Toggle task completion status
- In-memory storage (no persistence)
- Menu-driven interface with numeric input
- Input validation and error handling

## Architecture

The application follows a simple layered architecture:

- **Models**: Contains the data models (Task, TaskList)
- **Services**: Contains the business logic (task_service)
- **CLI**: Contains the user interface components (menu, input handling, display formatting)
- **Utils**: Contains utility functions (error handling)

## File Structure

```
src/
├── models/           # Data models
│   ├── __init__.py
│   ├── task.py       # Task model
│   ├── task_list.py  # TaskList model
│   └── validation.py # Validation functions
├── services/         # Business logic
│   ├── __init__.py
│   └── task_service.py
├── cli/              # Command-line interface
│   ├── __init__.py
│   ├── menu.py       # Main menu interface
│   ├── input_handler.py # Input handling
│   ├── message_handler.py # Message display
│   └── display_formatter.py # Display formatting
├── utils/            # Utilities
│   ├── __init__.py
│   └── error_handler.py
└── main.py           # Application entry point
```

## Running the Application

To run the application:

```bash
python src/main.py
```

## Testing

The application includes unit and integration tests:

```bash
# Run all tests
pytest

# Run unit tests
pytest tests/unit/

# Run integration tests
pytest tests/integration/
```