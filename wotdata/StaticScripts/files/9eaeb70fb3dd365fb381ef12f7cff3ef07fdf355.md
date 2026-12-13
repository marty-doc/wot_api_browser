# Static script analysis

- Source: scripts/common/site-packages/future-1.0.0/tkinter/dialog.py
- Source type: loose
- Package: 
- SHA-1: 8f1ac86ef7dd5917e3e9003ed61b460d1dcf3c24
- Status: **SOURCE_PARSED**
- Module: dialog

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments


## Imports and inheritance

- dialog -> __future__ (IMPORTS, line 2)
- dialog -> future.utils (IMPORTS, line 3)
- dialog -> tkinter.dialog (IMPORTS, line 5)
- dialog -> Dialog (IMPORTS, line 8)

## Function and method calls

- dialog -> ImportError (line 10)

## Attribute access


## Control flow and exception handling

- IF in dialog (line 4)
- TRY_EXCEPT in dialog (line 7)
- EXCEPT in dialog (line 9)
- RAISE in dialog (line 10)

## Name references

- PY3 in dialog (line 4)
- ImportError in dialog (line 9)
- ImportError in dialog (line 10)
