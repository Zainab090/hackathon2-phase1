# Quickstart Guide: Console Todo App

## Prerequisites
- Python 3.13+ installed
- Linux/WSL2 environment (as per constitution)

## Setup
1. Clone or download the project
2. Navigate to the project directory
3. Ensure Python 3.13+ is available in your environment

## Running the Application
1. Navigate to the project root directory
2. Execute: `python src/main.py` (or whatever the main file is named)
3. The application will start and display the main menu

## Using the Application
1. The main menu will display numbered options (1-6)
2. Enter the number corresponding to your desired action
3. Follow the prompts for each operation
4. To exit, select option 6 from the main menu

## Basic Operations
- **Add Task**: Select option 1, then enter the task title and optionally a description
- **View Tasks**: Select option 2 to see all tasks with their details
- **Update Task**: Select option 3, enter the task ID and new details
- **Delete Task**: Select option 4, enter the task ID to delete
- **Toggle Completion**: Select option 5, enter the task ID to toggle its status
- **Exit**: Select option 6 to quit the application

## Error Handling
- If you enter invalid input, an error message will be displayed
- The application will continue running and return you to the main menu
- If you enter a non-existent task ID, an error message will be shown

## Development
- All source code is located in the `/src` directory
- Tests are located in the `/tests` directory
- Run tests with: `pytest` (if using pytest framework)