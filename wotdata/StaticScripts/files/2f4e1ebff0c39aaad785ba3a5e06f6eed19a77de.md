# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_royale_reward_points.pyc
- Source type: loose
- Package: 
- SHA-1: 58cfc276c32db9c16095fe86ce53a179390935f2
- Status: **BYTECODE_DECOMPILED**
- Module: battle_royale_reward_points

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BattleRoyaleRewardPoints — class (line 5)
  - Bases: ViewModel
- BattleRoyaleRewardPoints.__slots__ — assignment (line 6)
- BattleRoyaleRewardPoints.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=0)
- BattleRoyaleRewardPoints.getSoloMode — method (line 11)
  - Arguments: self
- BattleRoyaleRewardPoints.setSoloMode — method (line 14)
  - Arguments: self; value
- BattleRoyaleRewardPoints.getSoloModeType — staticmethod (line 17)
  - Decorators: Name(id='staticmethod', ctx=Load())
- BattleRoyaleRewardPoints.getSquadMode — method (line 21)
  - Arguments: self
- BattleRoyaleRewardPoints.setSquadMode — method (line 24)
  - Arguments: self; value
- BattleRoyaleRewardPoints.getSquadModeType — staticmethod (line 27)
  - Decorators: Name(id='staticmethod', ctx=Load())
- BattleRoyaleRewardPoints._initialize — method (line 31)
  - Arguments: self

## Imports and inheritance

- battle_royale_reward_points -> frameworks.wulf (IMPORTS, line 2)
- battle_royale_reward_points -> gui.impl.gen.view_models.views.lobby.battle_pass.tooltips.reward_points_by_place_model (IMPORTS, line 3)
- battle_royale_reward_points.BattleRoyaleRewardPoints -> ViewModel (INHERITS, line 5)

## Function and method calls

- BattleRoyaleRewardPoints.__init__ -> super().__init__ (line 9)
- BattleRoyaleRewardPoints.__init__ -> super (line 9)
- BattleRoyaleRewardPoints.getSoloMode -> self._getArray (line 12)
- BattleRoyaleRewardPoints.setSoloMode -> self._setArray (line 15)
- BattleRoyaleRewardPoints.getSquadMode -> self._getArray (line 22)
- BattleRoyaleRewardPoints.setSquadMode -> self._setArray (line 25)
- BattleRoyaleRewardPoints._initialize -> super()._initialize (line 32)
- BattleRoyaleRewardPoints._initialize -> super (line 32)
- BattleRoyaleRewardPoints._initialize -> self._addArrayProperty (line 33)
- BattleRoyaleRewardPoints._initialize -> Array (line 33)
- BattleRoyaleRewardPoints._initialize -> self._addArrayProperty (line 34)
- BattleRoyaleRewardPoints._initialize -> Array (line 34)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getArray [LOAD] (line 12)
- self._setArray [LOAD] (line 15)
- self._getArray [LOAD] (line 22)
- self._setArray [LOAD] (line 25)
- super()._initialize [LOAD] (line 32)
- self._addArrayProperty [LOAD] (line 33)
- self._addArrayProperty [LOAD] (line 34)

## Control flow and exception handling

- RETURN in BattleRoyaleRewardPoints.getSoloMode (line 12)
- RETURN in BattleRoyaleRewardPoints.getSoloModeType (line 19)
- RETURN in BattleRoyaleRewardPoints.getSquadMode (line 22)
- RETURN in BattleRoyaleRewardPoints.getSquadModeType (line 29)

## Name references

- super in BattleRoyaleRewardPoints.__init__ (line 9)
- BattleRoyaleRewardPoints in BattleRoyaleRewardPoints.__init__ (line 9)
- self in BattleRoyaleRewardPoints.__init__ (line 9)
- properties in BattleRoyaleRewardPoints.__init__ (line 9)
- commands in BattleRoyaleRewardPoints.__init__ (line 9)
- self in BattleRoyaleRewardPoints.getSoloMode (line 12)
- self in BattleRoyaleRewardPoints.setSoloMode (line 15)
- value in BattleRoyaleRewardPoints.setSoloMode (line 15)
- RewardPointsByPlaceModel in BattleRoyaleRewardPoints.getSoloModeType (line 19)
- self in BattleRoyaleRewardPoints.getSquadMode (line 22)
- self in BattleRoyaleRewardPoints.setSquadMode (line 25)
- value in BattleRoyaleRewardPoints.setSquadMode (line 25)
- RewardPointsByPlaceModel in BattleRoyaleRewardPoints.getSquadModeType (line 29)
- super in BattleRoyaleRewardPoints._initialize (line 32)
- BattleRoyaleRewardPoints in BattleRoyaleRewardPoints._initialize (line 32)
- self in BattleRoyaleRewardPoints._initialize (line 32)
- self in BattleRoyaleRewardPoints._initialize (line 33)
- Array in BattleRoyaleRewardPoints._initialize (line 33)
- self in BattleRoyaleRewardPoints._initialize (line 34)
- Array in BattleRoyaleRewardPoints._initialize (line 34)
