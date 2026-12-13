# Static script analysis

- Source: scripts/client/gui/impl/utils/data.pyc
- Source type: loose
- Package: 
- SHA-1: 4064dba97859831be8faf0ac6d0fd71607fcc1cb
- Status: **BYTECODE_DECOMPILED**
- Module: data

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- T — assignment (line 6)
- findIndexes — function (line 8)
  - Arguments: arr; predicate
- findItems — function (line 12)
  - Arguments: arr; predicate

## Imports and inheritance

- data -> __future__ (IMPORTS, line 2)
- data -> typing (IMPORTS, line 3)
- data -> frameworks.wulf (IMPORTS, line 5)

## Function and method calls

- data -> typing.TypeVar (line 6)
- findIndexes -> enumerate (line 9)
- findIndexes -> predicate (line 9)
- findItems -> predicate (line 13)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 4)
- typing.TypeVar [LOAD] (line 6)

## Control flow and exception handling

- IF in data (line 4)
- RETURN in findIndexes (line 9)
- RETURN in findItems (line 13)

## Name references

- typing in data (line 4)
- typing in data (line 6)
- idx in findIndexes (line 9)
- enumerate in findIndexes (line 9)
- arr in findIndexes (line 9)
- predicate in findIndexes (line 9)
- item in findIndexes (line 9)
- item in findItems (line 13)
- arr in findItems (line 13)
- predicate in findItems (line 13)
- item in findItems (line 13)
