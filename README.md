# Student Analytics Manager

A modular, command-line application built to manage student records and perform statistical analysis on academic performance. 

## Architecture

The project is divided into three core modules:
* `main.py`: The entry point. Handles the interactive menu, user input validation, and routes requests to the backend.
* `students_ops.py`: The data layer. Manages the global state (in-memory dictionary) and handles all CRUD (Create, Read, Update, Delete) operations.
* `analytics.py`: The business logic layer. Performs mathematical calculations, aggregations, and custom sorting on the student data.

## Data Schema

Data is stored in-memory as a nested dictionary (Dictionary of Dictionaries) to allow for $O(1)$ fast ID lookups.

**Example Record:**
```json
{
    "101": {
        "personal_info": {"name": "Ashok", "gender": "m", "phone": "12345-67890"},
        "academic_info": {"attendance": 76.89, "marks": [68.0, 56.0, 82.0]}
    }
}