# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/battle_booster_slot_model.pyc
- Source type: loose
- Package: 
- SHA-1: 484fb98d5de6ffc4404e00f66ebd4ee580176a30
- Status: **BYTECODE_DECOMPILED**
- Module: battle_booster_slot_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BattleBoosterSlotModel — class (line 4)
  - Bases: BaseSlotModel
- BattleBoosterSlotModel.__slots__ — assignment (line 5)
- BattleBoosterSlotModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=24); Num(n=0)
- BattleBoosterSlotModel.getDescription — method (line 10)
  - Arguments: self
- BattleBoosterSlotModel.setDescription — method (line 13)
  - Arguments: self; value
- BattleBoosterSlotModel.getIsBuyMoreVisible — method (line 16)
  - Arguments: self
- BattleBoosterSlotModel.setIsBuyMoreVisible — method (line 19)
  - Arguments: self; value
- BattleBoosterSlotModel.getIsBuyMoreDisabled — method (line 22)
  - Arguments: self
- BattleBoosterSlotModel.setIsBuyMoreDisabled — method (line 25)
  - Arguments: self; value
- BattleBoosterSlotModel._initialize — method (line 28)
  - Arguments: self

## Imports and inheritance

- battle_booster_slot_model -> gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model (IMPORTS, line 2)
- battle_booster_slot_model.BattleBoosterSlotModel -> BaseSlotModel (INHERITS, line 4)

## Function and method calls

- BattleBoosterSlotModel.__init__ -> super().__init__ (line 8)
- BattleBoosterSlotModel.__init__ -> super (line 8)
- BattleBoosterSlotModel.getDescription -> self._getString (line 11)
- BattleBoosterSlotModel.setDescription -> self._setString (line 14)
- BattleBoosterSlotModel.getIsBuyMoreVisible -> self._getBool (line 17)
- BattleBoosterSlotModel.setIsBuyMoreVisible -> self._setBool (line 20)
- BattleBoosterSlotModel.getIsBuyMoreDisabled -> self._getBool (line 23)
- BattleBoosterSlotModel.setIsBuyMoreDisabled -> self._setBool (line 26)
- BattleBoosterSlotModel._initialize -> super()._initialize (line 29)
- BattleBoosterSlotModel._initialize -> super (line 29)
- BattleBoosterSlotModel._initialize -> self._addStringProperty (line 30)
- BattleBoosterSlotModel._initialize -> self._addBoolProperty (line 31)
- BattleBoosterSlotModel._initialize -> self._addBoolProperty (line 32)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- self._getBool [LOAD] (line 17)
- self._setBool [LOAD] (line 20)
- self._getBool [LOAD] (line 23)
- self._setBool [LOAD] (line 26)
- super()._initialize [LOAD] (line 29)
- self._addStringProperty [LOAD] (line 30)
- self._addBoolProperty [LOAD] (line 31)
- self._addBoolProperty [LOAD] (line 32)

## Control flow and exception handling

- RETURN in BattleBoosterSlotModel.getDescription (line 11)
- RETURN in BattleBoosterSlotModel.getIsBuyMoreVisible (line 17)
- RETURN in BattleBoosterSlotModel.getIsBuyMoreDisabled (line 23)

## Name references

- super in BattleBoosterSlotModel.__init__ (line 8)
- BattleBoosterSlotModel in BattleBoosterSlotModel.__init__ (line 8)
- self in BattleBoosterSlotModel.__init__ (line 8)
- properties in BattleBoosterSlotModel.__init__ (line 8)
- commands in BattleBoosterSlotModel.__init__ (line 8)
- self in BattleBoosterSlotModel.getDescription (line 11)
- self in BattleBoosterSlotModel.setDescription (line 14)
- value in BattleBoosterSlotModel.setDescription (line 14)
- self in BattleBoosterSlotModel.getIsBuyMoreVisible (line 17)
- self in BattleBoosterSlotModel.setIsBuyMoreVisible (line 20)
- value in BattleBoosterSlotModel.setIsBuyMoreVisible (line 20)
- self in BattleBoosterSlotModel.getIsBuyMoreDisabled (line 23)
- self in BattleBoosterSlotModel.setIsBuyMoreDisabled (line 26)
- value in BattleBoosterSlotModel.setIsBuyMoreDisabled (line 26)
- super in BattleBoosterSlotModel._initialize (line 29)
- BattleBoosterSlotModel in BattleBoosterSlotModel._initialize (line 29)
- self in BattleBoosterSlotModel._initialize (line 29)
- self in BattleBoosterSlotModel._initialize (line 30)
- self in BattleBoosterSlotModel._initialize (line 31)
- True in BattleBoosterSlotModel._initialize (line 31)
- self in BattleBoosterSlotModel._initialize (line 32)
- False in BattleBoosterSlotModel._initialize (line 32)
