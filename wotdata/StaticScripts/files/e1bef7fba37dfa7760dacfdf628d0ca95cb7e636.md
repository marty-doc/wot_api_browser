# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/tooltips/umg_reward_model.pyc
- Source type: loose
- Package: 
- SHA-1: 69b0213b287801dea1fc37f45519b6b5884f5e4f
- Status: **BYTECODE_DECOMPILED**
- Module: umg_reward_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- UmgRewardModel — class (line 4)
  - Bases: IconBonusModel
- UmgRewardModel.__slots__ — assignment (line 5)
- UmgRewardModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=10); Num(n=0)
- UmgRewardModel.getIsLocked — method (line 10)
  - Arguments: self
- UmgRewardModel.setIsLocked — method (line 13)
  - Arguments: self; value
- UmgRewardModel._initialize — method (line 16)
  - Arguments: self

## Imports and inheritance

- umg_reward_model -> gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model (IMPORTS, line 2)
- umg_reward_model.UmgRewardModel -> IconBonusModel (INHERITS, line 4)

## Function and method calls

- UmgRewardModel.__init__ -> super().__init__ (line 8)
- UmgRewardModel.__init__ -> super (line 8)
- UmgRewardModel.getIsLocked -> self._getBool (line 11)
- UmgRewardModel.setIsLocked -> self._setBool (line 14)
- UmgRewardModel._initialize -> super()._initialize (line 17)
- UmgRewardModel._initialize -> super (line 17)
- UmgRewardModel._initialize -> self._addBoolProperty (line 18)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getBool [LOAD] (line 11)
- self._setBool [LOAD] (line 14)
- super()._initialize [LOAD] (line 17)
- self._addBoolProperty [LOAD] (line 18)

## Control flow and exception handling

- RETURN in UmgRewardModel.getIsLocked (line 11)

## Name references

- super in UmgRewardModel.__init__ (line 8)
- UmgRewardModel in UmgRewardModel.__init__ (line 8)
- self in UmgRewardModel.__init__ (line 8)
- properties in UmgRewardModel.__init__ (line 8)
- commands in UmgRewardModel.__init__ (line 8)
- self in UmgRewardModel.getIsLocked (line 11)
- self in UmgRewardModel.setIsLocked (line 14)
- value in UmgRewardModel.setIsLocked (line 14)
- super in UmgRewardModel._initialize (line 17)
- UmgRewardModel in UmgRewardModel._initialize (line 17)
- self in UmgRewardModel._initialize (line 17)
- self in UmgRewardModel._initialize (line 18)
- False in UmgRewardModel._initialize (line 18)
