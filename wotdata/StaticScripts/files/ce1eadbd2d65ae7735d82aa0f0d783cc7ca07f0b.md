# Static script analysis

- Source: scripts/common/site-packages/future-1.0.0/future/moves/tkinter/ttk.py
- Source type: loose
- Package: 
- SHA-1: a59fdcbe08f7f29f8aec40eef6077c5cdb023a3d
- Status: **SOURCE_PARSED**
- Module: ttk

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments


## Imports and inheritance

- ttk -> __future__ (IMPORTS, line 2)
- ttk -> future.utils (IMPORTS, line 3)
- ttk -> tkinter.ttk (IMPORTS, line 5)
- ttk -> ttk (IMPORTS, line 8)

## Function and method calls

- ttk -> ImportError (line 10)

## Attribute access


## Control flow and exception handling

- IF in ttk (line 4)
- TRY_EXCEPT in ttk (line 7)
- EXCEPT in ttk (line 9)
- RAISE in ttk (line 10)

## Name references

- PY3 in ttk (line 4)
- ImportError in ttk (line 9)
- ImportError in ttk (line 10)
