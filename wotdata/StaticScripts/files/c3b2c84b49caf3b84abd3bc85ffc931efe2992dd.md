# Static script analysis

- Source: scripts/common/py2to3/moves/socketserver.pyc
- Source type: loose
- Package: 
- SHA-1: 0d43a548f50c8b53a3138729e188f582a3f5a77f
- Status: **BYTECODE_DECOMPILED**
- Module: socketserver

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

- socketserver -> __future__ (IMPORTS, line 2)
- socketserver -> SocketServer (IMPORTS, line 4)
- socketserver -> socketserver (IMPORTS, line 6)

## Function and method calls


## Attribute access


## Control flow and exception handling

- TRY_EXCEPT in socketserver (line 3)
- EXCEPT in socketserver (line 5)

## Name references

- ImportError in socketserver (line 5)
