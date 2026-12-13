# Static script analysis

- Source: scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_battle_royale_widget_model.py
- Source type: loose
- Package: 
- SHA-1: c0ee7fe196448b90f360129e8b739a389a73e693
- Status: **SOURCE_PARSED**
- Module: mode_selector_battle_royale_widget_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BattleRoyaleProgressionStatus — class (line 5)
  - Bases: Enum
- BattleRoyaleProgressionStatus.DISABLED — assignment (line 6)
- BattleRoyaleProgressionStatus.ACTIVE — assignment (line 7)
- ModeSelectorBattleRoyaleWidgetModel — class (line 10)
  - Bases: ModeSelectorBaseWidgetModel
- ModeSelectorBattleRoyaleWidgetModel.__slots__ — assignment (line 11)
- ModeSelectorBattleRoyaleWidgetModel.__init__ — method (line 13)
  - Arguments: self; properties; commands
  - Defaults: Num(n=5); Num(n=0)
- ModeSelectorBattleRoyaleWidgetModel.getStatus — method (line 16)
  - Arguments: self
- ModeSelectorBattleRoyaleWidgetModel.setStatus — method (line 19)
  - Arguments: self; value
- ModeSelectorBattleRoyaleWidgetModel.getCurrentStage — method (line 22)
  - Arguments: self
- ModeSelectorBattleRoyaleWidgetModel.setCurrentStage — method (line 25)
  - Arguments: self; value
- ModeSelectorBattleRoyaleWidgetModel.getStageCurrentPoints — method (line 28)
  - Arguments: self
- ModeSelectorBattleRoyaleWidgetModel.setStageCurrentPoints — method (line 31)
  - Arguments: self; value
- ModeSelectorBattleRoyaleWidgetModel.getStageMaximumPoints — method (line 34)
  - Arguments: self
- ModeSelectorBattleRoyaleWidgetModel.setStageMaximumPoints — method (line 37)
  - Arguments: self; value
- ModeSelectorBattleRoyaleWidgetModel._initialize — method (line 40)
  - Arguments: self

## Imports and inheritance

- mode_selector_battle_royale_widget_model -> enum (IMPORTS, line 2)
- mode_selector_battle_royale_widget_model -> gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_base_widget_model (IMPORTS, line 3)
- mode_selector_battle_royale_widget_model.BattleRoyaleProgressionStatus -> Enum (INHERITS, line 5)
- mode_selector_battle_royale_widget_model.ModeSelectorBattleRoyaleWidgetModel -> ModeSelectorBaseWidgetModel (INHERITS, line 10)

## Function and method calls

- ModeSelectorBattleRoyaleWidgetModel.__init__ -> super().__init__ (line 14)
- ModeSelectorBattleRoyaleWidgetModel.__init__ -> super (line 14)
- ModeSelectorBattleRoyaleWidgetModel.getStatus -> BattleRoyaleProgressionStatus (line 17)
- ModeSelectorBattleRoyaleWidgetModel.getStatus -> self._getString (line 17)
- ModeSelectorBattleRoyaleWidgetModel.setStatus -> self._setString (line 20)
- ModeSelectorBattleRoyaleWidgetModel.getCurrentStage -> self._getNumber (line 23)
- ModeSelectorBattleRoyaleWidgetModel.setCurrentStage -> self._setNumber (line 26)
- ModeSelectorBattleRoyaleWidgetModel.getStageCurrentPoints -> self._getNumber (line 29)
- ModeSelectorBattleRoyaleWidgetModel.setStageCurrentPoints -> self._setNumber (line 32)
- ModeSelectorBattleRoyaleWidgetModel.getStageMaximumPoints -> self._getNumber (line 35)
- ModeSelectorBattleRoyaleWidgetModel.setStageMaximumPoints -> self._setNumber (line 38)
- ModeSelectorBattleRoyaleWidgetModel._initialize -> super()._initialize (line 41)
- ModeSelectorBattleRoyaleWidgetModel._initialize -> super (line 41)
- ModeSelectorBattleRoyaleWidgetModel._initialize -> self._addStringProperty (line 42)
- ModeSelectorBattleRoyaleWidgetModel._initialize -> self._addNumberProperty (line 43)
- ModeSelectorBattleRoyaleWidgetModel._initialize -> self._addNumberProperty (line 44)
- ModeSelectorBattleRoyaleWidgetModel._initialize -> self._addNumberProperty (line 45)

## Attribute access

- super().__init__ [LOAD] (line 14)
- self._getString [LOAD] (line 17)
- self._setString [LOAD] (line 20)
- value.value [LOAD] (line 20)
- self._getNumber [LOAD] (line 23)
- self._setNumber [LOAD] (line 26)
- self._getNumber [LOAD] (line 29)
- self._setNumber [LOAD] (line 32)
- self._getNumber [LOAD] (line 35)
- self._setNumber [LOAD] (line 38)
- super()._initialize [LOAD] (line 41)
- self._addStringProperty [LOAD] (line 42)
- self._addNumberProperty [LOAD] (line 43)
- self._addNumberProperty [LOAD] (line 44)
- self._addNumberProperty [LOAD] (line 45)

## Control flow and exception handling

- RETURN in ModeSelectorBattleRoyaleWidgetModel.getStatus (line 17)
- RETURN in ModeSelectorBattleRoyaleWidgetModel.getCurrentStage (line 23)
- RETURN in ModeSelectorBattleRoyaleWidgetModel.getStageCurrentPoints (line 29)
- RETURN in ModeSelectorBattleRoyaleWidgetModel.getStageMaximumPoints (line 35)

## Name references

- super in ModeSelectorBattleRoyaleWidgetModel.__init__ (line 14)
- ModeSelectorBattleRoyaleWidgetModel in ModeSelectorBattleRoyaleWidgetModel.__init__ (line 14)
- self in ModeSelectorBattleRoyaleWidgetModel.__init__ (line 14)
- properties in ModeSelectorBattleRoyaleWidgetModel.__init__ (line 14)
- commands in ModeSelectorBattleRoyaleWidgetModel.__init__ (line 14)
- BattleRoyaleProgressionStatus in ModeSelectorBattleRoyaleWidgetModel.getStatus (line 17)
- self in ModeSelectorBattleRoyaleWidgetModel.getStatus (line 17)
- self in ModeSelectorBattleRoyaleWidgetModel.setStatus (line 20)
- value in ModeSelectorBattleRoyaleWidgetModel.setStatus (line 20)
- self in ModeSelectorBattleRoyaleWidgetModel.getCurrentStage (line 23)
- self in ModeSelectorBattleRoyaleWidgetModel.setCurrentStage (line 26)
- value in ModeSelectorBattleRoyaleWidgetModel.setCurrentStage (line 26)
- self in ModeSelectorBattleRoyaleWidgetModel.getStageCurrentPoints (line 29)
- self in ModeSelectorBattleRoyaleWidgetModel.setStageCurrentPoints (line 32)
- value in ModeSelectorBattleRoyaleWidgetModel.setStageCurrentPoints (line 32)
- self in ModeSelectorBattleRoyaleWidgetModel.getStageMaximumPoints (line 35)
- self in ModeSelectorBattleRoyaleWidgetModel.setStageMaximumPoints (line 38)
- value in ModeSelectorBattleRoyaleWidgetModel.setStageMaximumPoints (line 38)
- super in ModeSelectorBattleRoyaleWidgetModel._initialize (line 41)
- ModeSelectorBattleRoyaleWidgetModel in ModeSelectorBattleRoyaleWidgetModel._initialize (line 41)
- self in ModeSelectorBattleRoyaleWidgetModel._initialize (line 41)
- self in ModeSelectorBattleRoyaleWidgetModel._initialize (line 42)
- self in ModeSelectorBattleRoyaleWidgetModel._initialize (line 43)
- self in ModeSelectorBattleRoyaleWidgetModel._initialize (line 44)
- self in ModeSelectorBattleRoyaleWidgetModel._initialize (line 45)
