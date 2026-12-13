# Static script analysis

- Source: scripts/client/gui/prb_control/entities/battle_session/legacy/ctx.py
- Source type: loose
- Package: 
- SHA-1: 7229366f33a84a062fcb4c371dc9aa45a95d51c0
- Status: **SOURCE_PARSED**
- Module: ctx

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- JoinBattleSessionCtx — class (line 9)
  - Bases: JoinLegacyCtx
  - Decorators: Call(func=Attribute(value=Name(id='ReprInjector', ctx=Load()), attr='withParent', ctx=Load()), args=[Tuple(elts=[Str(s='getID'), Str(s='prbID')], ctx=Load()), Tuple(elts=[Str(s='getPrbTypeName'), Str(s='type')], ctx=Load()), Tuple(elts=[Str(s='getPrbClusterId'), Str(s='prbClusterID')], ctx=Load()), Tuple(elts=[Str(s='getWaitingID'), Str(s='waitingID')], ctx=Load())], keywords=[], starargs=None, kwargs=None)
- JoinBattleSessionCtx.__slots__ — assignment (line 12)
- JoinBattleSessionCtx.__init__ — method (line 14)
  - Arguments: self; prbID; prbType; prbClusterID; waitingID; flags
  - Defaults: Str(s=''); Attribute(value=Name(id='FUNCTIONAL_FLAG', ctx=Load()), attr='UNDEFINED', ctx=Load())
- BattleSessionSetPlayerStateCtx — class (line 18)
  - Bases: SetPlayerStateCtx
- BattleSessionSetPlayerStateCtx.getVehicleInventoryID — method (line 20)
  - Arguments: self
- BattleSessionSetPlayerStateCtx.getVehicleInventoryID.bonusType — assignment (line 21)

## Imports and inheritance

- ctx -> CurrentVehicle (IMPORTS, line 2)
- ctx -> constants (IMPORTS, line 3)
- ctx -> gui.prb_control.entities.base.legacy.ctx (IMPORTS, line 4)
- ctx -> gui.prb_control.prb_getters (IMPORTS, line 5)
- ctx -> gui.prb_control.settings (IMPORTS, line 6)
- ctx -> gui.shared.utils.decorators (IMPORTS, line 7)
- ctx.JoinBattleSessionCtx -> JoinLegacyCtx (INHERITS, line 9)
- ctx.BattleSessionSetPlayerStateCtx -> SetPlayerStateCtx (INHERITS, line 18)

## Function and method calls

- JoinBattleSessionCtx.__init__ -> super().__init__ (line 15)
- JoinBattleSessionCtx.__init__ -> super (line 15)
- BattleSessionSetPlayerStateCtx.getVehicleInventoryID -> getPrebattleSettings (line 21)
- BattleSessionSetPlayerStateCtx.getVehicleInventoryID -> super().getVehicleInventoryID (line 24)
- BattleSessionSetPlayerStateCtx.getVehicleInventoryID -> super (line 24)

## Attribute access

- super().__init__ [LOAD] (line 15)
- g_currentVehicle.item.name [LOAD] (line 22)
- g_currentVehicle.item [LOAD] (line 22)
- ARENA_BONUS_TYPE.TOURNAMENT_COMP7 [LOAD] (line 22)
- super().getVehicleInventoryID [LOAD] (line 24)

## Control flow and exception handling

- IF in BattleSessionSetPlayerStateCtx.getVehicleInventoryID (line 22)
- RETURN in BattleSessionSetPlayerStateCtx.getVehicleInventoryID (line 23)
- RETURN in BattleSessionSetPlayerStateCtx.getVehicleInventoryID (line 24)

## Name references

- super in JoinBattleSessionCtx.__init__ (line 15)
- JoinBattleSessionCtx in JoinBattleSessionCtx.__init__ (line 15)
- self in JoinBattleSessionCtx.__init__ (line 15)
- prbID in JoinBattleSessionCtx.__init__ (line 15)
- prbType in JoinBattleSessionCtx.__init__ (line 15)
- prbClusterID in JoinBattleSessionCtx.__init__ (line 15)
- waitingID in JoinBattleSessionCtx.__init__ (line 15)
- flags in JoinBattleSessionCtx.__init__ (line 15)
- getPrebattleSettings in BattleSessionSetPlayerStateCtx.getVehicleInventoryID (line 21)
- g_currentVehicle in BattleSessionSetPlayerStateCtx.getVehicleInventoryID (line 22)
- OBSERVER_VEH_NAME in BattleSessionSetPlayerStateCtx.getVehicleInventoryID (line 22)
- bonusType in BattleSessionSetPlayerStateCtx.getVehicleInventoryID (line 22)
- ARENA_BONUS_TYPE in BattleSessionSetPlayerStateCtx.getVehicleInventoryID (line 22)
- OBSERVER_VEH_INVENTORY_ID in BattleSessionSetPlayerStateCtx.getVehicleInventoryID (line 23)
- super in BattleSessionSetPlayerStateCtx.getVehicleInventoryID (line 24)
- BattleSessionSetPlayerStateCtx in BattleSessionSetPlayerStateCtx.getVehicleInventoryID (line 24)
- self in BattleSessionSetPlayerStateCtx.getVehicleInventoryID (line 24)
