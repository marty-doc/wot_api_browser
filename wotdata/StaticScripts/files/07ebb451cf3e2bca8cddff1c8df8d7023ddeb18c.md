# Static script analysis

- Source: scripts/client/grinch/gui/prb_control/entities/pre_queue/permissions.pyc
- Source type: loose
- Package: 
- SHA-1: 7e614e8db05fb339f0a8812609964753c4bef24f
- Status: **BYTECODE_DECOMPILED**
- Module: permissions

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- GrinchPermissions — class (line 7)
  - Bases: PreQueuePermissions
- GrinchPermissions.grinchCtrl — assignment (line 8)
- GrinchPermissions.canCreateSquad — method (line 10)
  - Arguments: self
- GrinchPermissions.canCreateSquad.canCreateSquad — assignment (line 11)

## Imports and inheritance

- permissions -> __future__ (IMPORTS, line 2)
- permissions -> gui.prb_control.entities.base.pre_queue.permissions (IMPORTS, line 3)
- permissions -> grinch.skeletons.battle_controller (IMPORTS, line 4)
- permissions -> helpers (IMPORTS, line 5)
- permissions.GrinchPermissions -> PreQueuePermissions (INHERITS, line 7)

## Function and method calls

- GrinchPermissions -> dependency.descriptor (line 8)
- GrinchPermissions.canCreateSquad -> super().canCreateSquad (line 11)
- GrinchPermissions.canCreateSquad -> super (line 11)
- GrinchPermissions.canCreateSquad -> self.grinchCtrl.isAvailable (line 12)

## Attribute access

- dependency.descriptor [LOAD] (line 8)
- super().canCreateSquad [LOAD] (line 11)
- self.grinchCtrl.isAvailable [LOAD] (line 12)
- self.grinchCtrl [LOAD] (line 12)

## Control flow and exception handling

- RETURN in GrinchPermissions.canCreateSquad (line 12)

## Name references

- dependency in GrinchPermissions (line 8)
- IGrinchController in GrinchPermissions (line 8)
- super in GrinchPermissions.canCreateSquad (line 11)
- GrinchPermissions in GrinchPermissions.canCreateSquad (line 11)
- self in GrinchPermissions.canCreateSquad (line 11)
- canCreateSquad in GrinchPermissions.canCreateSquad (line 12)
- self in GrinchPermissions.canCreateSquad (line 12)
