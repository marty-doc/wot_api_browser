# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/ColorSettingsViewMeta.py
- Source type: loose
- Package: 
- SHA-1: 788adaab4e9cda5cb07cd1b4142afaaeea6b211a
- Status: **SOURCE_PARSED**
- Module: ColorSettingsViewMeta

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ColorSettingsViewMeta — class (line 4)
  - Bases: View
- ColorSettingsViewMeta.onClose — method (line 6)
  - Arguments: self
- ColorSettingsViewMeta.onApply — method (line 9)
  - Arguments: self; diff
- ColorSettingsViewMeta.onReset — method (line 12)
  - Arguments: self
- ColorSettingsViewMeta.onSettingsChange — method (line 15)
  - Arguments: self; settingName; settingValue
- ColorSettingsViewMeta.onTabSelected — method (line 18)
  - Arguments: self; selectedTab
- ColorSettingsViewMeta.setViewWidth — method (line 21)
  - Arguments: self; value
- ColorSettingsViewMeta.moveSpace — method (line 24)
  - Arguments: self; x; y; delta
- ColorSettingsViewMeta.as_initDataS — method (line 27)
  - Arguments: self; data
- ColorSettingsViewMeta.as_updateDataS — method (line 31)
  - Arguments: self; selectedTab; data

## Imports and inheritance

- ColorSettingsViewMeta -> gui.Scaleform.framework.entities.View (IMPORTS, line 2)
- ColorSettingsViewMeta.ColorSettingsViewMeta -> View (INHERITS, line 4)

## Function and method calls

- ColorSettingsViewMeta.onClose -> self._printOverrideError (line 7)
- ColorSettingsViewMeta.onApply -> self._printOverrideError (line 10)
- ColorSettingsViewMeta.onReset -> self._printOverrideError (line 13)
- ColorSettingsViewMeta.onSettingsChange -> self._printOverrideError (line 16)
- ColorSettingsViewMeta.onTabSelected -> self._printOverrideError (line 19)
- ColorSettingsViewMeta.setViewWidth -> self._printOverrideError (line 22)
- ColorSettingsViewMeta.moveSpace -> self._printOverrideError (line 25)
- ColorSettingsViewMeta.as_initDataS -> self._isDAAPIInited (line 28)
- ColorSettingsViewMeta.as_initDataS -> self.flashObject.as_initData (line 29)
- ColorSettingsViewMeta.as_updateDataS -> self._isDAAPIInited (line 32)
- ColorSettingsViewMeta.as_updateDataS -> self.flashObject.as_updateData (line 33)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._printOverrideError [LOAD] (line 10)
- self._printOverrideError [LOAD] (line 13)
- self._printOverrideError [LOAD] (line 16)
- self._printOverrideError [LOAD] (line 19)
- self._printOverrideError [LOAD] (line 22)
- self._printOverrideError [LOAD] (line 25)
- self._isDAAPIInited [LOAD] (line 28)
- self.flashObject.as_initData [LOAD] (line 29)
- self.flashObject [LOAD] (line 29)
- self._isDAAPIInited [LOAD] (line 32)
- self.flashObject.as_updateData [LOAD] (line 33)
- self.flashObject [LOAD] (line 33)

## Control flow and exception handling

- IF in ColorSettingsViewMeta.as_initDataS (line 28)
- RETURN in ColorSettingsViewMeta.as_initDataS (line 29)
- IF in ColorSettingsViewMeta.as_updateDataS (line 32)
- RETURN in ColorSettingsViewMeta.as_updateDataS (line 33)

## Name references

- self in ColorSettingsViewMeta.onClose (line 7)
- self in ColorSettingsViewMeta.onApply (line 10)
- self in ColorSettingsViewMeta.onReset (line 13)
- self in ColorSettingsViewMeta.onSettingsChange (line 16)
- self in ColorSettingsViewMeta.onTabSelected (line 19)
- self in ColorSettingsViewMeta.setViewWidth (line 22)
- self in ColorSettingsViewMeta.moveSpace (line 25)
- self in ColorSettingsViewMeta.as_initDataS (line 28)
- self in ColorSettingsViewMeta.as_initDataS (line 29)
- data in ColorSettingsViewMeta.as_initDataS (line 29)
- self in ColorSettingsViewMeta.as_updateDataS (line 32)
- self in ColorSettingsViewMeta.as_updateDataS (line 33)
- selectedTab in ColorSettingsViewMeta.as_updateDataS (line 33)
- data in ColorSettingsViewMeta.as_updateDataS (line 33)
