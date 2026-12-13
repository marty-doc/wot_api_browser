# Static script analysis

- Source: scripts/common/site-packages/future-1.0.0/future/moves/socketserver.py
- Source type: loose
- Package: 
- SHA-1: 118cec03d414d0884fd762473be668f1a5d09586
- Status: **SOURCE_PARSED**
- Module: socketserver

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- __future_module__ — assignment (line 7)

## Imports and inheritance

- socketserver -> __future__ (IMPORTS, line 2)
- socketserver -> future.utils (IMPORTS, line 3)
- socketserver -> socketserver (IMPORTS, line 5)
- socketserver -> SocketServer (IMPORTS, line 8)

## Function and method calls


## Attribute access


## Control flow and exception handling

- IF in socketserver (line 4)

## Name references

- PY3 in socketserver (line 4)
- True in socketserver (line 7)
