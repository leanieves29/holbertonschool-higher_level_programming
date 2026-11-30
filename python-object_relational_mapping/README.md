# Python Object Relational Mapping

This project introduces Object Relational Mapping (ORM) concepts using Python, MySQL, MySQLdb, and SQLAlchemy.

The goal is to learn how Python applications interact with relational databases while following software engineering best practices such as documentation, code style compliance, modularity, and database security.

## Learning Objectives

By completing this project, I am learning to:

- Connect Python applications to MySQL databases
- Execute SQL queries from Python
- Use the MySQLdb module
- Use SQLAlchemy ORM
- Retrieve and manipulate database records
- Work with command-line arguments
- Follow PEP 8 / pycodestyle standards
- Write properly documented Python modules and functions
- Understand the relationship between relational databases and Python objects

## Requirements

### General

- Allowed editors: `vi`, `vim`, `emacs`
- Ubuntu 20.04 LTS
- Python 3.8.5
- MySQLdb 2.0.x
- SQLAlchemy 1.4.x
- All files end with a new line
- First line of every executable script:

```python
#!/usr/bin/python3
```

- All files must be executable
- Code must comply with pycodestyle (2.7.*)
- All modules, classes, and functions must contain meaningful documentation
- SQLAlchemy's `execute()` method is not allowed when prohibited by project requirements

## Project Structure

```text
python-object_relational_mapping/
├── README.md
└── 0-select_states.py
```

## Current Tasks

### Task 0 - Get All States

Write a Python script that:

- Connects to a MySQL server running on localhost
- Accepts username, password, and database name as command-line arguments
- Retrieves all records from the `states` table
- Sorts results by `id`
- Displays results as Python tuples

Example:

```sh
./0-select_states.py holberton holberton hbtn_0e_0_usa
```

Output:

```text
(1, 'California')
(2, 'Arizona')
(3, 'Texas')
(4, 'New York')
(5, 'Nevada')
```

## Technologies Used

- Python
- MySQL
- MySQLdb
- SQLAlchemy
- Ubuntu Linux
- Git
- GitHub

## Author

Leani Eves Holberton School Student