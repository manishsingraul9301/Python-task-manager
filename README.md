
# Python Command-Line Task Manager

## About
A simple command-line task manager built using Python.

## Features
- Add tasks
- List all tasks
- Complete tasks
- Delete tasks
- Filter tasks by status
- Filter tasks by due date
- JSON file storage

## Installation

Install Python 3.

Install pytest:

pip install pytest

## Usage

Add a task:

python task_manager.py add "Learn Python"

List tasks:

python task_manager.py list

Complete a task:

python task_manager.py done 1

Delete a task:

python task_manager.py delete 1

Filter pending tasks:

python task_manager.py list --status pending

Filter by due date:

python task_manager.py list --due-before 2026-12-30

## Run Tests

pytest -v

## Technologies
- Python
- Argparse
- JSON
- Pytest
