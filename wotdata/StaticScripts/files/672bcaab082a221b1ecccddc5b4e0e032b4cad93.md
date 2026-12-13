# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_fun_random_widget_model.pyc
- Source type: loose
- Package: 
- SHA-1: 61f32b721d755ae541e0ceb234d2c8fc97c0fb78
- Status: **BYTECODE_DECOMPILED**
- Module: mode_selector_fun_random_widget_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SimpleFunProgressionStatus — class (line 5)
  - Bases: Enum
- SimpleFunProgressionStatus.DISABLED — assignment (line 6)
- SimpleFunProgressionStatus.ACTIVE — assignment (line 7)
- SimpleFunProgressionStatus.RESETTABLE — assignment (line 8)
- ModeSelectorFunRandomWidgetModel — class (line 11)
  - Bases: ModeSelectorBaseWidgetModel
- ModeSelectorFunRandomWidgetModel.__slots__ — assignment (line 12)
- ModeSelectorFunRandomWidgetModel.__init__ — method (line 14)
  - Arguments: self; properties; commands
  - Defaults: Num(n=7); Num(n=0)
- ModeSelectorFunRandomWidgetModel.getStatus — method (line 17)
  - Arguments: self
- ModeSelectorFunRandomWidgetModel.setStatus — method (line 20)
  - Arguments: self; value
- ModeSelectorFunRandomWidgetModel.getCurrentStage — method (line 23)
  - Arguments: self
- ModeSelectorFunRandomWidgetModel.setCurrentStage — method (line 26)
  - Arguments: self; value
- ModeSelectorFunRandomWidgetModel.getStatusTimer — method (line 29)
  - Arguments: self
- ModeSelectorFunRandomWidgetModel.setStatusTimer — method (line 32)
  - Arguments: self; value
- ModeSelectorFunRandomWidgetModel.getStageCurrentPoints — method (line 35)
  - Arguments: self
- ModeSelectorFunRandomWidgetModel.setStageCurrentPoints — method (line 38)
  - Arguments: self; value
- ModeSelectorFunRandomWidgetModel.getStageMaximumPoints — method (line 41)
  - Arguments: self
- ModeSelectorFunRandomWidgetModel.setStageMaximumPoints — method (line 44)
  - Arguments: self; value
- ModeSelectorFunRandomWidgetModel.getConditionText — method (line 47)
  - Arguments: self
- ModeSelectorFunRandomWidgetModel.setConditionText — method (line 50)
  - Arguments: self; value
- ModeSelectorFunRandomWidgetModel._initialize — method (line 53)
  - Arguments: self

## Imports and inheritance

- mode_selector_fun_random_widget_model -> enum (IMPORTS, line 2)
- mode_selector_fun_random_widget_model -> gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_base_widget_model (IMPORTS, line 3)
- mode_selector_fun_random_widget_model.SimpleFunProgressionStatus -> Enum (INHERITS, line 5)
- mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel -> ModeSelectorBaseWidgetModel (INHERITS, line 11)

## Function and method calls

- ModeSelectorFunRandomWidgetModel.__init__ -> super().__init__ (line 15)
- ModeSelectorFunRandomWidgetModel.__init__ -> super (line 15)
- ModeSelectorFunRandomWidgetModel.getStatus -> SimpleFunProgressionStatus (line 18)
- ModeSelectorFunRandomWidgetModel.getStatus -> self._getString (line 18)
- ModeSelectorFunRandomWidgetModel.setStatus -> self._setString (line 21)
- ModeSelectorFunRandomWidgetModel.getCurrentStage -> self._getNumber (line 24)
- ModeSelectorFunRandomWidgetModel.setCurrentStage -> self._setNumber (line 27)
- ModeSelectorFunRandomWidgetModel.getStatusTimer -> self._getNumber (line 30)
- ModeSelectorFunRandomWidgetModel.setStatusTimer -> self._setNumber (line 33)
- ModeSelectorFunRandomWidgetModel.getStageCurrentPoints -> self._getNumber (line 36)
- ModeSelectorFunRandomWidgetModel.setStageCurrentPoints -> self._setNumber (line 39)
- ModeSelectorFunRandomWidgetModel.getStageMaximumPoints -> self._getNumber (line 42)
- ModeSelectorFunRandomWidgetModel.setStageMaximumPoints -> self._setNumber (line 45)
- ModeSelectorFunRandomWidgetModel.getConditionText -> self._getString (line 48)
- ModeSelectorFunRandomWidgetModel.setConditionText -> self._setString (line 51)
- ModeSelectorFunRandomWidgetModel._initialize -> super()._initialize (line 54)
- ModeSelectorFunRandomWidgetModel._initialize -> super (line 54)
- ModeSelectorFunRandomWidgetModel._initialize -> self._addStringProperty (line 55)
- ModeSelectorFunRandomWidgetModel._initialize -> self._addNumberProperty (line 56)
- ModeSelectorFunRandomWidgetModel._initialize -> self._addNumberProperty (line 57)
- ModeSelectorFunRandomWidgetModel._initialize -> self._addNumberProperty (line 58)
- ModeSelectorFunRandomWidgetModel._initialize -> self._addNumberProperty (line 59)
- ModeSelectorFunRandomWidgetModel._initialize -> self._addStringProperty (line 60)

## Attribute access

- super().__init__ [LOAD] (line 15)
- self._getString [LOAD] (line 18)
- self._setString [LOAD] (line 21)
- value.value [LOAD] (line 21)
- self._getNumber [LOAD] (line 24)
- self._setNumber [LOAD] (line 27)
- self._getNumber [LOAD] (line 30)
- self._setNumber [LOAD] (line 33)
- self._getNumber [LOAD] (line 36)
- self._setNumber [LOAD] (line 39)
- self._getNumber [LOAD] (line 42)
- self._setNumber [LOAD] (line 45)
- self._getString [LOAD] (line 48)
- self._setString [LOAD] (line 51)
- super()._initialize [LOAD] (line 54)
- self._addStringProperty [LOAD] (line 55)
- self._addNumberProperty [LOAD] (line 56)
- self._addNumberProperty [LOAD] (line 57)
- self._addNumberProperty [LOAD] (line 58)
- self._addNumberProperty [LOAD] (line 59)
- self._addStringProperty [LOAD] (line 60)

## Control flow and exception handling

- RETURN in ModeSelectorFunRandomWidgetModel.getStatus (line 18)
- RETURN in ModeSelectorFunRandomWidgetModel.getCurrentStage (line 24)
- RETURN in ModeSelectorFunRandomWidgetModel.getStatusTimer (line 30)
- RETURN in ModeSelectorFunRandomWidgetModel.getStageCurrentPoints (line 36)
- RETURN in ModeSelectorFunRandomWidgetModel.getStageMaximumPoints (line 42)
- RETURN in ModeSelectorFunRandomWidgetModel.getConditionText (line 48)

## Name references

- super in ModeSelectorFunRandomWidgetModel.__init__ (line 15)
- ModeSelectorFunRandomWidgetModel in ModeSelectorFunRandomWidgetModel.__init__ (line 15)
- self in ModeSelectorFunRandomWidgetModel.__init__ (line 15)
- properties in ModeSelectorFunRandomWidgetModel.__init__ (line 15)
- commands in ModeSelectorFunRandomWidgetModel.__init__ (line 15)
- SimpleFunProgressionStatus in ModeSelectorFunRandomWidgetModel.getStatus (line 18)
- self in ModeSelectorFunRandomWidgetModel.getStatus (line 18)
- self in ModeSelectorFunRandomWidgetModel.setStatus (line 21)
- value in ModeSelectorFunRandomWidgetModel.setStatus (line 21)
- self in ModeSelectorFunRandomWidgetModel.getCurrentStage (line 24)
- self in ModeSelectorFunRandomWidgetModel.setCurrentStage (line 27)
- value in ModeSelectorFunRandomWidgetModel.setCurrentStage (line 27)
- self in ModeSelectorFunRandomWidgetModel.getStatusTimer (line 30)
- self in ModeSelectorFunRandomWidgetModel.setStatusTimer (line 33)
- value in ModeSelectorFunRandomWidgetModel.setStatusTimer (line 33)
- self in ModeSelectorFunRandomWidgetModel.getStageCurrentPoints (line 36)
- self in ModeSelectorFunRandomWidgetModel.setStageCurrentPoints (line 39)
- value in ModeSelectorFunRandomWidgetModel.setStageCurrentPoints (line 39)
- self in ModeSelectorFunRandomWidgetModel.getStageMaximumPoints (line 42)
- self in ModeSelectorFunRandomWidgetModel.setStageMaximumPoints (line 45)
- value in ModeSelectorFunRandomWidgetModel.setStageMaximumPoints (line 45)
- self in ModeSelectorFunRandomWidgetModel.getConditionText (line 48)
- self in ModeSelectorFunRandomWidgetModel.setConditionText (line 51)
- value in ModeSelectorFunRandomWidgetModel.setConditionText (line 51)
- super in ModeSelectorFunRandomWidgetModel._initialize (line 54)
- ModeSelectorFunRandomWidgetModel in ModeSelectorFunRandomWidgetModel._initialize (line 54)
- self in ModeSelectorFunRandomWidgetModel._initialize (line 54)
- self in ModeSelectorFunRandomWidgetModel._initialize (line 55)
- self in ModeSelectorFunRandomWidgetModel._initialize (line 56)
- self in ModeSelectorFunRandomWidgetModel._initialize (line 57)
- self in ModeSelectorFunRandomWidgetModel._initialize (line 58)
- self in ModeSelectorFunRandomWidgetModel._initialize (line 59)
- self in ModeSelectorFunRandomWidgetModel._initialize (line 60)
