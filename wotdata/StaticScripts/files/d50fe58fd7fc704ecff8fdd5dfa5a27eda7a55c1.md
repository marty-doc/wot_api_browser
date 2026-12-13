# Static script analysis

- Source: scripts/client/grinch/gui/battle_control/controllers/hit_direction_control.pyc
- Source type: loose
- Package: 
- SHA-1: 63c777395d132a6890727dbf4f5ccbb5dbc241be
- Status: **BYTECODE_DECOMPILED**
- Module: hit_direction_control

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- GrinchHitDamagePull — class (line 6)
  - Bases: HitDamagePull
- GrinchHitDamagePull._MAX_INDICATORS — assignment (line 7)
- GrinchHitDamagePull.maxIndicators — staticmethod (line 9)
  - Decorators: Name(id='staticmethod', ctx=Load())
- GrinchHitDirectionController — class (line 14)
  - Bases: HitDirectionController
- GrinchHitDirectionController._DAMAGE_PULL_CLASS — assignment (line 15)
- GrinchHitDirectionControllerPlayer — class (line 18)
  - Bases: HitDirectionControllerPlayer

## Imports and inheritance

- hit_direction_control -> __future__ (IMPORTS, line 2)
- hit_direction_control -> gui.battle_control.controllers.hit_direction_ctrl (IMPORTS, line 3)
- hit_direction_control -> gui.battle_control.controllers.hit_direction_ctrl.pulls (IMPORTS, line 4)
- hit_direction_control.GrinchHitDamagePull -> HitDamagePull (INHERITS, line 6)
- hit_direction_control.GrinchHitDirectionController -> HitDirectionController (INHERITS, line 14)
- hit_direction_control.GrinchHitDirectionControllerPlayer -> HitDirectionControllerPlayer (INHERITS, line 18)

## Function and method calls


## Attribute access

- GrinchHitDamagePull._MAX_INDICATORS [LOAD] (line 11)

## Control flow and exception handling

- RETURN in GrinchHitDamagePull.maxIndicators (line 11)

## Name references

- GrinchHitDamagePull in GrinchHitDamagePull.maxIndicators (line 11)
- GrinchHitDamagePull in GrinchHitDirectionController (line 15)
