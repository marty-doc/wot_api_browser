# Static script analysis

- Source: scripts/client/ArenaObserverInfo.pyc
- Source type: loose
- Package: 
- SHA-1: cf6085874495b94090a8b1e89dc07e44cb56e967
- Status: **BYTECODE_DECOMPILED**
- Module: ArenaObserverInfo

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ArenaObserverInfo — class (line 8)
  - Bases: BigWorld.Entity
- ArenaObserverInfo.sessionProvider — assignment (line 9)
- ArenaObserverInfo.onEnterWorld — method (line 11)
  - Arguments: self; prereqs
- ArenaObserverInfo.onLeaveWorld — method (line 14)
  - Arguments: self
- ArenaObserverInfo.onDynamicComponentCreated — method (line 17)
  - Arguments: self; component

## Imports and inheritance

- ArenaObserverInfo -> __future__ (IMPORTS, line 2)
- ArenaObserverInfo -> BigWorld (IMPORTS, line 3)
- ArenaObserverInfo -> debug_utils (IMPORTS, line 4)
- ArenaObserverInfo -> helpers (IMPORTS, line 5)
- ArenaObserverInfo -> skeletons.gui.battle_session (IMPORTS, line 6)
- ArenaObserverInfo.ArenaObserverInfo -> BigWorld.Entity (INHERITS, line 8)

## Function and method calls

- ArenaObserverInfo -> dependency.descriptor (line 9)
- ArenaObserverInfo.onEnterWorld -> BigWorld.player().arena.registerArenaObserverInfo (line 12)
- ArenaObserverInfo.onEnterWorld -> BigWorld.player (line 12)
- ArenaObserverInfo.onLeaveWorld -> BigWorld.player().arena.unregisterArenaObserverInfo (line 15)
- ArenaObserverInfo.onLeaveWorld -> BigWorld.player (line 15)
- ArenaObserverInfo.onDynamicComponentCreated -> LOG_DEBUG_DEV (line 18)

## Attribute access

- dependency.descriptor [LOAD] (line 9)
- BigWorld.player().arena.registerArenaObserverInfo [LOAD] (line 12)
- BigWorld.player().arena [LOAD] (line 12)
- BigWorld.player [LOAD] (line 12)
- BigWorld.player().arena.unregisterArenaObserverInfo [LOAD] (line 15)
- BigWorld.player().arena [LOAD] (line 15)
- BigWorld.player [LOAD] (line 15)

## Control flow and exception handling


## Name references

- dependency in ArenaObserverInfo (line 9)
- IBattleSessionProvider in ArenaObserverInfo (line 9)
- BigWorld in ArenaObserverInfo.onEnterWorld (line 12)
- self in ArenaObserverInfo.onEnterWorld (line 12)
- BigWorld in ArenaObserverInfo.onLeaveWorld (line 15)
- self in ArenaObserverInfo.onLeaveWorld (line 15)
- LOG_DEBUG_DEV in ArenaObserverInfo.onDynamicComponentCreated (line 18)
- component in ArenaObserverInfo.onDynamicComponentCreated (line 18)
