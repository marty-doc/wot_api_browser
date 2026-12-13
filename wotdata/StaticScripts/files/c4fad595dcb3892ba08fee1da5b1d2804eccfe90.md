# Static script analysis

- Source: scripts/common/site-packages/future-1.0.0/future/moves/tkinter/commondialog.pyc
- Source type: loose
- Package: 
- SHA-1: e1f8c1b57c348c66176b46d6b23ef2a8ff9e88ed
- Status: **BYTECODE_DECOMPILED**
- Module: commondialog

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments


## Imports and inheritance

- commondialog -> __future__ (IMPORTS, line 2)
- commondialog -> future.utils (IMPORTS, line 3)
- commondialog -> tkinter.commondialog (IMPORTS, line 5)
- commondialog -> tkCommonDialog (IMPORTS, line 8)

## Function and method calls

- commondialog -> ImportError (line 10)

## Attribute access


## Control flow and exception handling

- IF in commondialog (line 4)
- TRY_EXCEPT in commondialog (line 7)
- EXCEPT in commondialog (line 9)
- RAISE in commondialog (line 10)

## Name references

- PY3 in commondialog (line 4)
- ImportError in commondialog (line 9)
- ImportError in commondialog (line 10)
