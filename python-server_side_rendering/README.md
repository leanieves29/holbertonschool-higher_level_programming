# Python, Server-Side Rendering

Python and Flask exercises that build pages and files from templates and data.

## Project

- **Program:** Holberton School, Full-Stack Software Engineering
- **Topic:** Templating and server-side rendering
- **Tools used:** Python 3, Flask, Jinja, SQLite, JSON, CSV

## Files

| File | Description |
|------|-------------|
| [`README.md`](./README.md) | Overview of this project |
| [`task_00_intro.py`](./task_00_intro.py) | Generates one invitation file per attendee from a template |
| [`template.txt`](./template.txt) | The invitation template |
| [`main_00.py`](./main_00.py) | Test script for task 0 |
| [`task_01_jinja.py`](./task_01_jinja.py) | Flask app with home, about and contact pages |
| [`task_02_logic.py`](./task_02_logic.py) | Lists items using a Jinja loop and condition |
| [`items.json`](./items.json) | Item data for task 2 |
| [`task_03_files.py`](./task_03_files.py) | Shows products from JSON or CSV, with an optional `id` filter |
| [`task_04_db.py`](./task_04_db.py) | Adds SQLite as a product source |
| [`products.json`](./products.json) | Product data in JSON |
| [`products.csv`](./products.csv) | Product data in CSV |
| [`create_db.py`](./create_db.py) | Creates and fills the products database |
| [`products.db`](./products.db) | SQLite products database |
| [`templates/`](./templates) | HTML templates, including the shared header and footer |

## Usage

Run the scripts from this folder:

```bash
python3 task_04_db.py
```

Then open `http://localhost:5000/products?source=sql` in your browser. The `source` can be `json`, `csv` or `sql`.

## Author

**Lea** · [GitHub: leanieves29](https://github.com/leanieves29)
