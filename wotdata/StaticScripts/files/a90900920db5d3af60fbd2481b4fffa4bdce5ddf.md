# Static script analysis

- Source: scripts/client/gui/Scaleform/framework/entities/abstract/AbstractViewMeta.pyc
- Source type: loose
- Package: 
- SHA-1: 25d3cf57b33c4c99f97334def594c6fd15506809
- Status: **BYTECODE_DECOMPILED**
- Module: AbstractViewMeta

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- AbstractViewMeta — class (line 4)
  - Bases: BaseDAAPIComponent
- AbstractViewMeta.onFocusIn — method (line 6)
  - Arguments: self; alias

## Imports and inheritance

- AbstractViewMeta -> gui.Scaleform.framework.entities.BaseDAAPIComponent (IMPORTS, line 2)
- AbstractViewMeta.AbstractViewMeta -> BaseDAAPIComponent (INHERITS, line 4)

## Function and method calls

- AbstractViewMeta.onFocusIn -> self._printOverrideError (line 7)

## Attribute access

- self._printOverrideError [LOAD] (line 7)

## Control flow and exception handling


## Name references

- self in AbstractViewMeta.onFocusIn (line 7)
