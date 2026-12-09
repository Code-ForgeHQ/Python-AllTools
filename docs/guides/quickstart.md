# Quickstart

## Install from a checkout

~~~bash
python -m pip install -e .
~~~

## Explore built-in tools

~~~bash
python -m python_alltools list
~~~

## Inspect code safely

~~~bash
python -m python_alltools inspect path/to/module.py
~~~

The inspector parses source into an AST and reports syntax errors, imports, functions, classes,
and TODO/FIXME markers. It does not import or execute the target file.

## Use modules without the engine

~~~python
from python_alltools.data_science import profile_csv
from python_alltools.cybersecurity import sha256_file

print(profile_csv("records.csv").to_dict())
print(sha256_file("records.csv"))
~~~

Install development dependencies and run python -m pytest to execute the test suite.
