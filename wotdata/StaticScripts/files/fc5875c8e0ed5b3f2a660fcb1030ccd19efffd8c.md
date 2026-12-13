# Static script analysis

- Source: scripts/common/site-packages/future-1.0.0/future/moves/tkinter/font.pyc
- Source type: loose
- Package: 
- SHA-1: e1ddbdd630c986e3fe2f69be2397faccaa4524cd
- Status: **BYTECODE_DECOMPILED**
- Module: font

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

- font -> __future__ (IMPORTS, line 2)
- font -> future.utils (IMPORTS, line 3)
- font -> tkinter.font (IMPORTS, line 5)
- font -> tkFont (IMPORTS, line 8)

## Function and method calls

- font -> ImportError (line 10)

## Attribute access


## Control flow and exception handling

- IF in font (line 4)
- TRY_EXCEPT in font (line 7)
- EXCEPT in font (line 9)
- RAISE in font (line 10)

## Name references

- PY3 in font (line 4)
- ImportError in font (line 9)
- ImportError in font (line 10)
