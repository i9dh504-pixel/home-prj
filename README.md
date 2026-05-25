# Automation Tools

Python-based personal automation tools.

## Requirements

- Project virtual environment: Python 3.11
- System Python can remain unchanged

## Run

From this folder:

```powershell
.\.venv\Scripts\Activate.ps1
python -m tools.hello_tool
```

Or run without activating:

```powershell
.\.venv\Scripts\python.exe -m tools.hello_tool
```

## Structure

```text
automation-tools/
  common/          Shared helpers used by multiple tools
  tools/           Individual automation tools
  scripts/         One-off scripts and maintenance commands
  tests/           Tests
```

## Adding A New Tool

Create a new folder under `tools/`:

```text
tools/
  my_new_tool/
    __init__.py
    __main__.py
```

Then run it with:

```powershell
python -m tools.my_new_tool
```
