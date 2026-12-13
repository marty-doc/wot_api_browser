# Static script analysis

- Source: scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/event_banner_view_model.py
- Source type: loose
- Package: 
- SHA-1: 52e47583fec7c0a040cc74a4b0c34726f9f50e92
- Status: **SOURCE_PARSED**
- Module: event_banner_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PerformanceRiskEnum — class (line 5)
  - Bases: Enum
- PerformanceRiskEnum.LOWRISK — assignment (line 6)
- PerformanceRiskEnum.MEDIUMRISK — assignment (line 7)
- PerformanceRiskEnum.HIGHRISK — assignment (line 8)
- EventBannerViewModel — class (line 11)
  - Bases: ViewModel
- EventBannerViewModel.__slots__ — assignment (line 12)
- EventBannerViewModel.__init__ — method (line 14)
  - Arguments: self; properties; commands
  - Defaults: Num(n=3); Num(n=1)
- EventBannerViewModel.getDate — method (line 17)
  - Arguments: self
- EventBannerViewModel.setDate — method (line 20)
  - Arguments: self; value
- EventBannerViewModel.getEndDate — method (line 23)
  - Arguments: self
- EventBannerViewModel.setEndDate — method (line 26)
  - Arguments: self; value
- EventBannerViewModel.getPerformanceRisk — method (line 29)
  - Arguments: self
- EventBannerViewModel.setPerformanceRisk — method (line 32)
  - Arguments: self; value
- EventBannerViewModel._initialize — method (line 35)
  - Arguments: self

## Imports and inheritance

- event_banner_view_model -> enum (IMPORTS, line 2)
- event_banner_view_model -> frameworks.wulf (IMPORTS, line 3)
- event_banner_view_model.PerformanceRiskEnum -> Enum (INHERITS, line 5)
- event_banner_view_model.EventBannerViewModel -> ViewModel (INHERITS, line 11)

## Function and method calls

- EventBannerViewModel.__init__ -> super().__init__ (line 15)
- EventBannerViewModel.__init__ -> super (line 15)
- EventBannerViewModel.getDate -> self._getNumber (line 18)
- EventBannerViewModel.setDate -> self._setNumber (line 21)
- EventBannerViewModel.getEndDate -> self._getNumber (line 24)
- EventBannerViewModel.setEndDate -> self._setNumber (line 27)
- EventBannerViewModel.getPerformanceRisk -> PerformanceRiskEnum (line 30)
- EventBannerViewModel.getPerformanceRisk -> self._getString (line 30)
- EventBannerViewModel.setPerformanceRisk -> self._setString (line 33)
- EventBannerViewModel._initialize -> super()._initialize (line 36)
- EventBannerViewModel._initialize -> super (line 36)
- EventBannerViewModel._initialize -> self._addNumberProperty (line 37)
- EventBannerViewModel._initialize -> self._addNumberProperty (line 38)
- EventBannerViewModel._initialize -> self._addStringProperty (line 39)
- EventBannerViewModel._initialize -> self._addCommand (line 40)

## Attribute access

- super().__init__ [LOAD] (line 15)
- self._getNumber [LOAD] (line 18)
- self._setNumber [LOAD] (line 21)
- self._getNumber [LOAD] (line 24)
- self._setNumber [LOAD] (line 27)
- self._getString [LOAD] (line 30)
- self._setString [LOAD] (line 33)
- value.value [LOAD] (line 33)
- super()._initialize [LOAD] (line 36)
- self._addNumberProperty [LOAD] (line 37)
- self._addNumberProperty [LOAD] (line 38)
- self._addStringProperty [LOAD] (line 39)
- self.onClick [STORE] (line 40)
- self._addCommand [LOAD] (line 40)

## Control flow and exception handling

- RETURN in EventBannerViewModel.getDate (line 18)
- RETURN in EventBannerViewModel.getEndDate (line 24)
- RETURN in EventBannerViewModel.getPerformanceRisk (line 30)
- ATTRIBUTE_ASSIGNMENT in EventBannerViewModel._initialize (line 40)

## Name references

- super in EventBannerViewModel.__init__ (line 15)
- EventBannerViewModel in EventBannerViewModel.__init__ (line 15)
- self in EventBannerViewModel.__init__ (line 15)
- properties in EventBannerViewModel.__init__ (line 15)
- commands in EventBannerViewModel.__init__ (line 15)
- self in EventBannerViewModel.getDate (line 18)
- self in EventBannerViewModel.setDate (line 21)
- value in EventBannerViewModel.setDate (line 21)
- self in EventBannerViewModel.getEndDate (line 24)
- self in EventBannerViewModel.setEndDate (line 27)
- value in EventBannerViewModel.setEndDate (line 27)
- PerformanceRiskEnum in EventBannerViewModel.getPerformanceRisk (line 30)
- self in EventBannerViewModel.getPerformanceRisk (line 30)
- self in EventBannerViewModel.setPerformanceRisk (line 33)
- value in EventBannerViewModel.setPerformanceRisk (line 33)
- super in EventBannerViewModel._initialize (line 36)
- EventBannerViewModel in EventBannerViewModel._initialize (line 36)
- self in EventBannerViewModel._initialize (line 36)
- self in EventBannerViewModel._initialize (line 37)
- self in EventBannerViewModel._initialize (line 38)
- self in EventBannerViewModel._initialize (line 39)
- self in EventBannerViewModel._initialize (line 40)
- self in EventBannerViewModel._initialize (line 40)
