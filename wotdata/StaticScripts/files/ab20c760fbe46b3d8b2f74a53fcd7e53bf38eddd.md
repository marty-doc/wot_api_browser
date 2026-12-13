# Static script analysis

- Source: scripts/client/gui/Scaleform/framework/entities/abstract/UILoggerManagerMeta.pyc
- Source type: loose
- Package: 
- SHA-1: 1bcf27f2f7cd7b4414f5c0740e5c20567dac6b08
- Status: **BYTECODE_DECOMPILED**
- Module: UILoggerManagerMeta

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- UILoggerManagerMeta — class (line 4)
  - Bases: BaseDAAPIComponent
- UILoggerManagerMeta.onLog — method (line 6)
  - Arguments: self; feature; group; action; logLevel; params

## Imports and inheritance

- UILoggerManagerMeta -> gui.Scaleform.framework.entities.BaseDAAPIComponent (IMPORTS, line 2)
- UILoggerManagerMeta.UILoggerManagerMeta -> BaseDAAPIComponent (INHERITS, line 4)

## Function and method calls

- UILoggerManagerMeta.onLog -> self._printOverrideError (line 7)

## Attribute access

- self._printOverrideError [LOAD] (line 7)

## Control flow and exception handling


## Name references

- self in UILoggerManagerMeta.onLog (line 7)
