# Static script analysis

- Source: scripts/client/FlagSpawnPoint.pyc
- Source type: loose
- Package: 
- SHA-1: 0221c5f9cfc9de681607bc898648bda04a9ca33a
- Status: **BYTECODE_DECOMPILED**
- Module: FlagSpawnPoint

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- FlagSpawnPoint — class (line 6)
  - Bases: BigWorld.UserDataObject
- FlagSpawnPoint.__init__ — method (line 8)
  - Arguments: self

## Imports and inheritance

- FlagSpawnPoint -> __future__ (IMPORTS, line 2)
- FlagSpawnPoint -> BigWorld (IMPORTS, line 3)
- FlagSpawnPoint -> debug_utils (IMPORTS, line 4)
- FlagSpawnPoint.FlagSpawnPoint -> BigWorld.UserDataObject (INHERITS, line 6)

## Function and method calls

- FlagSpawnPoint.__init__ -> BigWorld.UserDataObject.__init__ (line 9)
- FlagSpawnPoint.__init__ -> LOG_DEBUG (line 10)

## Attribute access

- BigWorld.UserDataObject.__init__ [LOAD] (line 9)
- BigWorld.UserDataObject [LOAD] (line 9)
- self.position [LOAD] (line 10)

## Control flow and exception handling


## Name references

- BigWorld in FlagSpawnPoint.__init__ (line 9)
- self in FlagSpawnPoint.__init__ (line 9)
- LOG_DEBUG in FlagSpawnPoint.__init__ (line 10)
- self in FlagSpawnPoint.__init__ (line 10)
