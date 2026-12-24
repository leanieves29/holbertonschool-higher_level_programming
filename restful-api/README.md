# RESTful API

Python scripts that consume a public API and build simple APIs with `http.server` and Flask, including authentication.

## Project

- **Program:** Holberton School, Full-Stack Software Engineering
- **Topic:** HTTP, REST APIs, Basic and JWT authentication
- **Tools used:** Python 3, `requests`, Flask, Flask-HTTPAuth, Flask-JWT-Extended

## Files

| File | Description |
| --- | --- |
| [README.md](./README.md) | Overview of this project |
| [task_02_requests.py](./task_02_requests.py) | Fetches posts, prints their titles and saves them to `posts.csv` |
| [main_02_requests.py](./main_02_requests.py) | Test script for task 2 |
| [task_03_http_server.py](./task_03_http_server.py) | API built with `http.server` on port 8000 |
| [task_04_flask.py](./task_04_flask.py) | Flask API that lists, shows and adds users in memory |
| [task_05_basic_security.py](./task_05_basic_security.py) | Basic Auth, JWT login and an admin-only route |

## Usage

Install the libraries, then run a script from this folder:

```bash
pip install requests Flask Flask-HTTPAuth Flask-JWT-Extended
python3 task_04_flask.py
```

In a second terminal:

```bash
curl -X POST -H "Content-Type: application/json" -d '{"username": "lea"}' http://localhost:5000/add_user
curl http://localhost:5000/data
```

**Note:** The secret key, demo passwords and debug mode in task 5 are for practice only, not for production.

## Author

**Lea** · [GitHub: leanieves29](https://github.com/leanieves29)
