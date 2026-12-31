# Python lessons

Standalone Python exercises and lesson examples, organized under `Exercises/` and `lessons/`. Most examples use only the Python standard library.

## Run an example

From the repository root, run a file by its path. Quote paths containing spaces or ampersands.

```powershell
python "Exercises/EX8&9/three.py"
python "lessons/project.py"
python "lessons/modules/sysmodule.py" Idrish Python
```

Some exercises prompt for input in the terminal.

## Checks

```powershell
python -m compileall -q .
python -m unittest discover -s tests
```

The `lessons/projects3.py` example is an unfinished, environment-specific CSV exercise and is not included in the automated runtime tests.
