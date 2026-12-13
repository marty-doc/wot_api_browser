# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/TankgirlsPopoverMeta.py
- Source type: loose
- Package: 
- SHA-1: 095850adbaef10a3a9e7eaee95f1b3f2715a23f8
- Status: **SOURCE_PARSED**
- Module: TankgirlsPopoverMeta

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- TankgirlsPopoverMeta — class (line 4)
  - Bases: SmartPopOverView
- TankgirlsPopoverMeta.onRecruitClick — method (line 6)
  - Arguments: self; idx
- TankgirlsPopoverMeta.as_setListDataProviderS — method (line 9)
  - Arguments: self; data

## Imports and inheritance

- TankgirlsPopoverMeta -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView (IMPORTS, line 2)
- TankgirlsPopoverMeta.TankgirlsPopoverMeta -> SmartPopOverView (INHERITS, line 4)

## Function and method calls

- TankgirlsPopoverMeta.onRecruitClick -> self._printOverrideError (line 7)
- TankgirlsPopoverMeta.as_setListDataProviderS -> self._isDAAPIInited (line 10)
- TankgirlsPopoverMeta.as_setListDataProviderS -> self.flashObject.as_setListDataProvider (line 11)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._isDAAPIInited [LOAD] (line 10)
- self.flashObject.as_setListDataProvider [LOAD] (line 11)
- self.flashObject [LOAD] (line 11)

## Control flow and exception handling

- IF in TankgirlsPopoverMeta.as_setListDataProviderS (line 10)
- RETURN in TankgirlsPopoverMeta.as_setListDataProviderS (line 11)

## Name references

- self in TankgirlsPopoverMeta.onRecruitClick (line 7)
- self in TankgirlsPopoverMeta.as_setListDataProviderS (line 10)
- self in TankgirlsPopoverMeta.as_setListDataProviderS (line 11)
- data in TankgirlsPopoverMeta.as_setListDataProviderS (line 11)
