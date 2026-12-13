# Static script analysis

- Source: scripts/common/arena_commands_data.pyc
- Source type: loose
- Package: 
- SHA-1: 5a1a18b9fac7ec533acd23c3cf93e8e691fd7e15
- Status: **BYTECODE_DECOMPILED**
- Module: arena_commands_data

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- HESH_MAP_SIZE — assignment (line 4)
- HESH_GRID_STEP — assignment (line 5)
- MAX_POSE_SIZE — assignment (line 6)
- getHashCode — function (line 8)
  - Arguments: pose
- ArenaCommandData — class (line 12)
  - Bases: namedtuple()
- ArenaCommandData.getCommandData — staticmethod (line 18)
  - Decorators: Name(id='staticmethod', ctx=Load())
- ArenaCommandData.getCommandData.data — assignment (line 21)

## Imports and inheritance

- arena_commands_data -> __future__ (IMPORTS, line 2)
- arena_commands_data -> collections (IMPORTS, line 3)
- arena_commands_data.ArenaCommandData -> namedtuple() (INHERITS, line 12)

## Function and method calls

- getHashCode -> sum (line 9)
- getHashCode -> int (line 9)
- getHashCode -> enumerate (line 9)
- ArenaCommandData.getCommandData -> ArenaCommandData (line 21)
- ArenaCommandData.getCommandData -> kwargs.get (line 21)
- ArenaCommandData.getCommandData -> kwargs.get (line 21)
- ArenaCommandData.getCommandData -> kwargs.get (line 21)
- ArenaCommandData.getCommandData -> kwargs.get (line 21)
- ArenaCommandData.getCommandData -> kwargs.get (line 21)
- ArenaCommandData.getCommandData -> kwargs.get (line 21)
- ArenaCommandData.getCommandData -> kwargs.get (line 21)
- ArenaCommandData.getCommandData -> getHashCode (line 22)
- arena_commands_data -> len (line 27)

## Attribute access

- kwargs.get [LOAD] (line 21)
- kwargs.get [LOAD] (line 21)
- kwargs.get [LOAD] (line 21)
- kwargs.get [LOAD] (line 21)
- kwargs.get [LOAD] (line 21)
- kwargs.get [LOAD] (line 21)
- kwargs.get [LOAD] (line 21)
- ArenaCommandData.__new__.__defaults__ [STORE] (line 27)
- ArenaCommandData.__new__ [LOAD] (line 27)
- ArenaCommandData._fields [LOAD] (line 27)

## Control flow and exception handling

- RETURN in getHashCode (line 9)
- IF in ArenaCommandData.getCommandData (line 20)
- RETURN in ArenaCommandData.getCommandData (line 22)
- RETURN in ArenaCommandData.getCommandData (line 24)
- ATTRIBUTE_ASSIGNMENT in arena_commands_data (line 27)

## Name references

- HESH_MAP_SIZE in arena_commands_data (line 6)
- HESH_GRID_STEP in arena_commands_data (line 6)
- sum in getHashCode (line 9)
- int in getHashCode (line 9)
- coord in getHashCode (line 9)
- HESH_MAP_SIZE in getHashCode (line 9)
- HESH_GRID_STEP in getHashCode (line 9)
- MAX_POSE_SIZE in getHashCode (line 9)
- i in getHashCode (line 9)
- enumerate in getHashCode (line 9)
- pose in getHashCode (line 9)
- kwargs in ArenaCommandData.getCommandData (line 20)
- ArenaCommandData in ArenaCommandData.getCommandData (line 21)
- kwargs in ArenaCommandData.getCommandData (line 21)
- kwargs in ArenaCommandData.getCommandData (line 21)
- kwargs in ArenaCommandData.getCommandData (line 21)
- kwargs in ArenaCommandData.getCommandData (line 21)
- kwargs in ArenaCommandData.getCommandData (line 21)
- kwargs in ArenaCommandData.getCommandData (line 21)
- kwargs in ArenaCommandData.getCommandData (line 21)
- getHashCode in ArenaCommandData.getCommandData (line 22)
- kwargs in ArenaCommandData.getCommandData (line 22)
- data in ArenaCommandData.getCommandData (line 22)
- None in ArenaCommandData.getCommandData (line 24)
- ArenaCommandData in arena_commands_data (line 27)
- None in arena_commands_data (line 27)
- len in arena_commands_data (line 27)
- ArenaCommandData in arena_commands_data (line 27)
