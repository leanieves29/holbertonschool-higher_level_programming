# Python Serialization

Python modules that turn data into JSON, pickle and XML files and read it back, and convert CSV to JSON.

## Project

- **Program:** Holberton School, Full-Stack Software Engineering
- **Topic:** Serialization and deserialization
- **Tools used:** Python 3 (`json`, `pickle`, `csv`, `xml.etree.ElementTree`)

## Files

| File | Description |
| --- | --- |
| [README.md](./README.md) | Overview of this project |
| [task_00_basic_serialization.py](./task_00_basic_serialization.py) | Saves a dictionary to a JSON file and loads it back |
| [task_01_pickle.py](./task_01_pickle.py) | Saves and loads a custom object with `pickle` |
| [task_02_csv.py](./task_02_csv.py) | Converts a CSV file into `data.json` |
| [task_03_xml.py](./task_03_xml.py) | Writes a dictionary to XML and reads it back (values return as strings) |

## Usage

These are modules, so import their functions. For example, from this folder:

```bash
python3 -c "from task_03_xml import *; serialize_to_xml({'name': 'Lea'}, 'data.xml'); print(deserialize_from_xml('data.xml'))"
```

This creates `data.xml` in the folder. Only load pickle files you trust.

## Author

**Lea** · [GitHub: leanieves29](https://github.com/leanieves29)
