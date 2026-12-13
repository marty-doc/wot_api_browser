# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/VehicleParametersMeta.py
- Source type: loose
- Package: 
- SHA-1: d5999eaafb477eec2ce8f3db941027aca1adf2ae
- Status: **SOURCE_PARSED**
- Module: VehicleParametersMeta

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- VehicleParametersMeta — class (line 4)
  - Bases: BaseDAAPIComponent
- VehicleParametersMeta.onParamClick — method (line 6)
  - Arguments: self; paramID
- VehicleParametersMeta.onListScroll — method (line 9)
  - Arguments: self
- VehicleParametersMeta.as_getDPS — method (line 12)
  - Arguments: self
- VehicleParametersMeta.as_setIsParamsAnimatedS — method (line 16)
  - Arguments: self; isParamsAnimated

## Imports and inheritance

- VehicleParametersMeta -> gui.Scaleform.framework.entities.BaseDAAPIComponent (IMPORTS, line 2)
- VehicleParametersMeta.VehicleParametersMeta -> BaseDAAPIComponent (INHERITS, line 4)

## Function and method calls

- VehicleParametersMeta.onParamClick -> self._printOverrideError (line 7)
- VehicleParametersMeta.onListScroll -> self._printOverrideError (line 10)
- VehicleParametersMeta.as_getDPS -> self._isDAAPIInited (line 13)
- VehicleParametersMeta.as_getDPS -> self.flashObject.as_getDP (line 14)
- VehicleParametersMeta.as_setIsParamsAnimatedS -> self._isDAAPIInited (line 17)
- VehicleParametersMeta.as_setIsParamsAnimatedS -> self.flashObject.as_setIsParamsAnimated (line 18)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._printOverrideError [LOAD] (line 10)
- self._isDAAPIInited [LOAD] (line 13)
- self.flashObject.as_getDP [LOAD] (line 14)
- self.flashObject [LOAD] (line 14)
- self._isDAAPIInited [LOAD] (line 17)
- self.flashObject.as_setIsParamsAnimated [LOAD] (line 18)
- self.flashObject [LOAD] (line 18)

## Control flow and exception handling

- IF in VehicleParametersMeta.as_getDPS (line 13)
- RETURN in VehicleParametersMeta.as_getDPS (line 14)
- IF in VehicleParametersMeta.as_setIsParamsAnimatedS (line 17)
- RETURN in VehicleParametersMeta.as_setIsParamsAnimatedS (line 18)

## Name references

- self in VehicleParametersMeta.onParamClick (line 7)
- self in VehicleParametersMeta.onListScroll (line 10)
- self in VehicleParametersMeta.as_getDPS (line 13)
- self in VehicleParametersMeta.as_getDPS (line 14)
- self in VehicleParametersMeta.as_setIsParamsAnimatedS (line 17)
- self in VehicleParametersMeta.as_setIsParamsAnimatedS (line 18)
- isParamsAnimated in VehicleParametersMeta.as_setIsParamsAnimatedS (line 18)
