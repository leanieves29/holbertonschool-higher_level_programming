# Python Object Relational Mapping

This project introduces Object Relational Mapping (ORM) concepts using Python, MySQL, MySQLdb and SQLAlchemy.

## Project

- **Program:** Holberton School, Full-Stack Software Engineering
- **Topic:** Databases and object-relational mapping
- **Tools used:** Python 3, MySQL, MySQLdb, SQLAlchemy

## Learning Objectives

- Connect Python applications to MySQL databases
- Execute SQL queries with the MySQLdb module
- Use SQLAlchemy ORM to retrieve and change records
- Work with command-line arguments
- Protect queries against SQL injection

## Requirements

- Ubuntu 20.04 LTS, Python 3.8.5
- MySQLdb 2.0.x and SQLAlchemy 1.4.x
- Executable scripts that follow pycodestyle and are documented

## Files

| File | Description |
|------|-------------|
| [`README.md`](./README.md) | Overview of this project |
| [`0-select_states.py`](./0-select_states.py) | Lists all states sorted by `id` |
| [`1-filter_states.py`](./1-filter_states.py) | Lists states starting with `N` |
| [`2-my_filter_states.py`](./2-my_filter_states.py) | Finds states by name (open to SQL injection) |
| [`3-my_safe_filter_states.py`](./3-my_safe_filter_states.py) | Finds states by name with a safe parameterized query |
| [`4-cities_by_state.py`](./4-cities_by_state.py) | Lists all cities with their state name |
| [`5-filter_cities.py`](./5-filter_cities.py) | Lists the cities of one state |
| [`model_state.py`](./model_state.py) | Defines the `State` model |
| [`7-model_state_fetch_all.py`](./7-model_state_fetch_all.py) | Lists all `State` objects |
| [`8-model_state_fetch_first.py`](./8-model_state_fetch_first.py) | Displays the first `State` object |
| [`9-model_state_filter_a.py`](./9-model_state_filter_a.py) | Lists states containing the letter `a` |
| [`10-model_state_my_get.py`](./10-model_state_my_get.py) | Displays the state matching a given name |
| [`11-model_state_insert.py`](./11-model_state_insert.py) | Adds the state Louisiana |
| [`12-model_state_update_id_2.py`](./12-model_state_update_id_2.py) | Renames the state with `id` 2 |
| [`13-model_state_delete_a.py`](./13-model_state_delete_a.py) | Deletes states containing the letter `a` |
| [`model_city.py`](./model_city.py) | Defines the `City` model |
| [`14-model_city_fetch_by_state.py`](./14-model_city_fetch_by_state.py) | Lists all cities with their state |

## Usage

With MySQL running on localhost, run a script from this folder with your username, password and database name:

```bash
./0-select_states.py <username> <password> <database>
```

**Note:** `11`, `12` and `13` change the database.

## Author

**Lea** · [GitHub: leanieves29](https://github.com/leanieves29)
