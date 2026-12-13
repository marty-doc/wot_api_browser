# Static script analysis

- Source: scripts/common/Lib/md5.pyc
- Source type: loose
- Package: 
- SHA-1: d01c4c1b61abe858834e78e3d4072f2989542fec
- Status: **BYTECODE_DECOMPILED**
- Module: md5

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- new — assignment (line 5)
- blocksize — assignment (line 6)
- digest_size — assignment (line 7)

## Imports and inheritance

- md5 -> warnings (IMPORTS, line 2)
- md5 -> hashlib (IMPORTS, line 4)

## Function and method calls

- md5 -> warnings.warn (line 3)

## Attribute access

- warnings.warn [LOAD] (line 3)

## Control flow and exception handling


## Name references

- warnings in md5 (line 3)
- DeprecationWarning in md5 (line 3)
- md5 in md5 (line 5)
