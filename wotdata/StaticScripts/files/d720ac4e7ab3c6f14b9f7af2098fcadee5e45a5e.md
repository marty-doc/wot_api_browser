# Static script analysis

- Source: scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/tooltips/event_banner_view_model.pyc
- Source type: loose
- Package: 
- SHA-1: 6e133df54646cc3a3803763af361dc25a34a93cf
- Status: **BYTECODE_DECOMPILED**
- Module: event_banner_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PerformanceRiskEnum — class (line 5)
  - Bases: Enum
- PerformanceRiskEnum.LOWRISK — assignment (line 6)
- PerformanceRiskEnum.MEDIUMRISK — assignment (line 7)
- PerformanceRiskEnum.HIGHRISK — assignment (line 8)
- State — class (line 11)
  - Bases: Enum
- State.INTRO — assignment (line 12)
- State.INPROGRESS — assignment (line 13)
- State.FROZEN — assignment (line 14)
- State.INANNOUNCEMENT — assignment (line 15)
- EventBannerViewModel — class (line 18)
  - Bases: ViewModel
- EventBannerViewModel.__slots__ — assignment (line 19)
- EventBannerViewModel.__init__ — method (line 21)
  - Arguments: self; properties; commands
  - Defaults: Num(n=8); Num(n=1)
- EventBannerViewModel.getDate — method (line 24)
  - Arguments: self
- EventBannerViewModel.setDate — method (line 27)
  - Arguments: self; value
- EventBannerViewModel.getEndDate — method (line 30)
  - Arguments: self
- EventBannerViewModel.setEndDate — method (line 33)
  - Arguments: self; value
- EventBannerViewModel.getIsNew — method (line 36)
  - Arguments: self
- EventBannerViewModel.setIsNew — method (line 39)
  - Arguments: self; value
- EventBannerViewModel.getPerformanceRisk — method (line 42)
  - Arguments: self
- EventBannerViewModel.setPerformanceRisk — method (line 45)
  - Arguments: self; value
- EventBannerViewModel.getMaxProgressionStep — method (line 48)
  - Arguments: self
- EventBannerViewModel.setMaxProgressionStep — method (line 51)
  - Arguments: self; value
- EventBannerViewModel.getFinishedLevelsCount — method (line 54)
  - Arguments: self
- EventBannerViewModel.setFinishedLevelsCount — method (line 57)
  - Arguments: self; value
- EventBannerViewModel.getNextTimeEnable — method (line 60)
  - Arguments: self
- EventBannerViewModel.setNextTimeEnable — method (line 63)
  - Arguments: self; value
- EventBannerViewModel.getState — method (line 66)
  - Arguments: self
- EventBannerViewModel.setState — method (line 69)
  - Arguments: self; value
- EventBannerViewModel._initialize — method (line 72)
  - Arguments: self

## Imports and inheritance

- event_banner_view_model -> enum (IMPORTS, line 2)
- event_banner_view_model -> frameworks.wulf (IMPORTS, line 3)
- event_banner_view_model.PerformanceRiskEnum -> Enum (INHERITS, line 5)
- event_banner_view_model.State -> Enum (INHERITS, line 11)
- event_banner_view_model.EventBannerViewModel -> ViewModel (INHERITS, line 18)

## Function and method calls

- EventBannerViewModel.__init__ -> super().__init__ (line 22)
- EventBannerViewModel.__init__ -> super (line 22)
- EventBannerViewModel.getDate -> self._getNumber (line 25)
- EventBannerViewModel.setDate -> self._setNumber (line 28)
- EventBannerViewModel.getEndDate -> self._getNumber (line 31)
- EventBannerViewModel.setEndDate -> self._setNumber (line 34)
- EventBannerViewModel.getIsNew -> self._getBool (line 37)
- EventBannerViewModel.setIsNew -> self._setBool (line 40)
- EventBannerViewModel.getPerformanceRisk -> PerformanceRiskEnum (line 43)
- EventBannerViewModel.getPerformanceRisk -> self._getString (line 43)
- EventBannerViewModel.setPerformanceRisk -> self._setString (line 46)
- EventBannerViewModel.getMaxProgressionStep -> self._getNumber (line 49)
- EventBannerViewModel.setMaxProgressionStep -> self._setNumber (line 52)
- EventBannerViewModel.getFinishedLevelsCount -> self._getNumber (line 55)
- EventBannerViewModel.setFinishedLevelsCount -> self._setNumber (line 58)
- EventBannerViewModel.getNextTimeEnable -> self._getNumber (line 61)
- EventBannerViewModel.setNextTimeEnable -> self._setNumber (line 64)
- EventBannerViewModel.getState -> State (line 67)
- EventBannerViewModel.getState -> self._getString (line 67)
- EventBannerViewModel.setState -> self._setString (line 70)
- EventBannerViewModel._initialize -> super()._initialize (line 73)
- EventBannerViewModel._initialize -> super (line 73)
- EventBannerViewModel._initialize -> self._addNumberProperty (line 74)
- EventBannerViewModel._initialize -> self._addNumberProperty (line 75)
- EventBannerViewModel._initialize -> self._addBoolProperty (line 76)
- EventBannerViewModel._initialize -> self._addStringProperty (line 77)
- EventBannerViewModel._initialize -> self._addNumberProperty (line 78)
- EventBannerViewModel._initialize -> self._addNumberProperty (line 79)
- EventBannerViewModel._initialize -> self._addNumberProperty (line 80)
- EventBannerViewModel._initialize -> self._addStringProperty (line 81)
- EventBannerViewModel._initialize -> self._addCommand (line 82)

## Attribute access

- super().__init__ [LOAD] (line 22)
- self._getNumber [LOAD] (line 25)
- self._setNumber [LOAD] (line 28)
- self._getNumber [LOAD] (line 31)
- self._setNumber [LOAD] (line 34)
- self._getBool [LOAD] (line 37)
- self._setBool [LOAD] (line 40)
- self._getString [LOAD] (line 43)
- self._setString [LOAD] (line 46)
- value.value [LOAD] (line 46)
- self._getNumber [LOAD] (line 49)
- self._setNumber [LOAD] (line 52)
- self._getNumber [LOAD] (line 55)
- self._setNumber [LOAD] (line 58)
- self._getNumber [LOAD] (line 61)
- self._setNumber [LOAD] (line 64)
- self._getString [LOAD] (line 67)
- self._setString [LOAD] (line 70)
- value.value [LOAD] (line 70)
- super()._initialize [LOAD] (line 73)
- self._addNumberProperty [LOAD] (line 74)
- self._addNumberProperty [LOAD] (line 75)
- self._addBoolProperty [LOAD] (line 76)
- self._addStringProperty [LOAD] (line 77)
- self._addNumberProperty [LOAD] (line 78)
- self._addNumberProperty [LOAD] (line 79)
- self._addNumberProperty [LOAD] (line 80)
- self._addStringProperty [LOAD] (line 81)
- self.onClick [STORE] (line 82)
- self._addCommand [LOAD] (line 82)

## Control flow and exception handling

- RETURN in EventBannerViewModel.getDate (line 25)
- RETURN in EventBannerViewModel.getEndDate (line 31)
- RETURN in EventBannerViewModel.getIsNew (line 37)
- RETURN in EventBannerViewModel.getPerformanceRisk (line 43)
- RETURN in EventBannerViewModel.getMaxProgressionStep (line 49)
- RETURN in EventBannerViewModel.getFinishedLevelsCount (line 55)
- RETURN in EventBannerViewModel.getNextTimeEnable (line 61)
- RETURN in EventBannerViewModel.getState (line 67)
- ATTRIBUTE_ASSIGNMENT in EventBannerViewModel._initialize (line 82)

## Name references

- super in EventBannerViewModel.__init__ (line 22)
- EventBannerViewModel in EventBannerViewModel.__init__ (line 22)
- self in EventBannerViewModel.__init__ (line 22)
- properties in EventBannerViewModel.__init__ (line 22)
- commands in EventBannerViewModel.__init__ (line 22)
- self in EventBannerViewModel.getDate (line 25)
- self in EventBannerViewModel.setDate (line 28)
- value in EventBannerViewModel.setDate (line 28)
- self in EventBannerViewModel.getEndDate (line 31)
- self in EventBannerViewModel.setEndDate (line 34)
- value in EventBannerViewModel.setEndDate (line 34)
- self in EventBannerViewModel.getIsNew (line 37)
- self in EventBannerViewModel.setIsNew (line 40)
- value in EventBannerViewModel.setIsNew (line 40)
- PerformanceRiskEnum in EventBannerViewModel.getPerformanceRisk (line 43)
- self in EventBannerViewModel.getPerformanceRisk (line 43)
- self in EventBannerViewModel.setPerformanceRisk (line 46)
- value in EventBannerViewModel.setPerformanceRisk (line 46)
- self in EventBannerViewModel.getMaxProgressionStep (line 49)
- self in EventBannerViewModel.setMaxProgressionStep (line 52)
- value in EventBannerViewModel.setMaxProgressionStep (line 52)
- self in EventBannerViewModel.getFinishedLevelsCount (line 55)
- self in EventBannerViewModel.setFinishedLevelsCount (line 58)
- value in EventBannerViewModel.setFinishedLevelsCount (line 58)
- self in EventBannerViewModel.getNextTimeEnable (line 61)
- self in EventBannerViewModel.setNextTimeEnable (line 64)
- value in EventBannerViewModel.setNextTimeEnable (line 64)
- State in EventBannerViewModel.getState (line 67)
- self in EventBannerViewModel.getState (line 67)
- self in EventBannerViewModel.setState (line 70)
- value in EventBannerViewModel.setState (line 70)
- super in EventBannerViewModel._initialize (line 73)
- EventBannerViewModel in EventBannerViewModel._initialize (line 73)
- self in EventBannerViewModel._initialize (line 73)
- self in EventBannerViewModel._initialize (line 74)
- self in EventBannerViewModel._initialize (line 75)
- self in EventBannerViewModel._initialize (line 76)
- False in EventBannerViewModel._initialize (line 76)
- self in EventBannerViewModel._initialize (line 77)
- self in EventBannerViewModel._initialize (line 78)
- self in EventBannerViewModel._initialize (line 79)
- self in EventBannerViewModel._initialize (line 80)
- self in EventBannerViewModel._initialize (line 81)
- self in EventBannerViewModel._initialize (line 82)
- self in EventBannerViewModel._initialize (line 82)
