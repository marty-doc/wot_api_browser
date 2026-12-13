# Static script analysis

- Source: scripts/client/skeletons/gui/platform/controller.pyc
- Source type: loose
- Package: 
- SHA-1: 212b1757aeba6a93fd17a5533499edbb4d03f194
- Status: **BYTECODE_DECOMPILED**
- Module: controller

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- IPlatformRequestController — class (line 4)
  - Bases: object
- IPlatformRequestController.init — method (line 6)
  - Arguments: self
- IPlatformRequestController.fini — method (line 9)
  - Arguments: self

## Imports and inheritance

- controller.IPlatformRequestController -> object (INHERITS, line 4)

## Function and method calls


## Attribute access


## Control flow and exception handling

- RAISE in IPlatformRequestController.init (line 7)
- RAISE in IPlatformRequestController.fini (line 10)

## Name references

- NotImplementedError in IPlatformRequestController.init (line 7)
- NotImplementedError in IPlatformRequestController.fini (line 10)
