# Lesson 0 — Set up a virtual environment

**Do this before Lesson 1.** A virtual environment keeps this course's Python
packages separate from other projects and from the system Python installation.

From the project root in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -c "import django; print(django.get_version())"
```

When activated, PowerShell should show `(.venv)` in the prompt. If script
activation is blocked by your machine's policy, use the environment's Python
directly instead:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py check
```

Activate the environment again whenever you reopen a terminal. To leave it,
run `deactivate`.
