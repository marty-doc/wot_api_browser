# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/AcousticPopoverMeta.py
- Source type: loose
- Package: 
- SHA-1: fb57f00219f4a4879e55efca9d0dd1c53d377620
- Status: **SOURCE_PARSED**
- Module: AcousticPopoverMeta

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- AcousticPopoverMeta — class (line 4)
  - Bases: SmartPopOverView
- AcousticPopoverMeta.onActionStart — method (line 6)
  - Arguments: self; actionID
- AcousticPopoverMeta.onSpeakerClick — method (line 9)
  - Arguments: self; speakerID
- AcousticPopoverMeta.as_setDataS — method (line 12)
  - Arguments: self; data
- AcousticPopoverMeta.as_onItemPlayS — method (line 16)
  - Arguments: self; itemsID
- AcousticPopoverMeta.as_onItemSelectS — method (line 20)
  - Arguments: self; itemsID
- AcousticPopoverMeta.as_setEnableS — method (line 24)
  - Arguments: self; isEnable
- AcousticPopoverMeta.as_updateBtnEnabledS — method (line 28)
  - Arguments: self; btnId; isEnabled

## Imports and inheritance

- AcousticPopoverMeta -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView (IMPORTS, line 2)
- AcousticPopoverMeta.AcousticPopoverMeta -> SmartPopOverView (INHERITS, line 4)

## Function and method calls

- AcousticPopoverMeta.onActionStart -> self._printOverrideError (line 7)
- AcousticPopoverMeta.onSpeakerClick -> self._printOverrideError (line 10)
- AcousticPopoverMeta.as_setDataS -> self._isDAAPIInited (line 13)
- AcousticPopoverMeta.as_setDataS -> self.flashObject.as_setData (line 14)
- AcousticPopoverMeta.as_onItemPlayS -> self._isDAAPIInited (line 17)
- AcousticPopoverMeta.as_onItemPlayS -> self.flashObject.as_onItemPlay (line 18)
- AcousticPopoverMeta.as_onItemSelectS -> self._isDAAPIInited (line 21)
- AcousticPopoverMeta.as_onItemSelectS -> self.flashObject.as_onItemSelect (line 22)
- AcousticPopoverMeta.as_setEnableS -> self._isDAAPIInited (line 25)
- AcousticPopoverMeta.as_setEnableS -> self.flashObject.as_setEnable (line 26)
- AcousticPopoverMeta.as_updateBtnEnabledS -> self._isDAAPIInited (line 29)
- AcousticPopoverMeta.as_updateBtnEnabledS -> self.flashObject.as_updateBtnEnabled (line 30)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._printOverrideError [LOAD] (line 10)
- self._isDAAPIInited [LOAD] (line 13)
- self.flashObject.as_setData [LOAD] (line 14)
- self.flashObject [LOAD] (line 14)
- self._isDAAPIInited [LOAD] (line 17)
- self.flashObject.as_onItemPlay [LOAD] (line 18)
- self.flashObject [LOAD] (line 18)
- self._isDAAPIInited [LOAD] (line 21)
- self.flashObject.as_onItemSelect [LOAD] (line 22)
- self.flashObject [LOAD] (line 22)
- self._isDAAPIInited [LOAD] (line 25)
- self.flashObject.as_setEnable [LOAD] (line 26)
- self.flashObject [LOAD] (line 26)
- self._isDAAPIInited [LOAD] (line 29)
- self.flashObject.as_updateBtnEnabled [LOAD] (line 30)
- self.flashObject [LOAD] (line 30)

## Control flow and exception handling

- IF in AcousticPopoverMeta.as_setDataS (line 13)
- RETURN in AcousticPopoverMeta.as_setDataS (line 14)
- IF in AcousticPopoverMeta.as_onItemPlayS (line 17)
- RETURN in AcousticPopoverMeta.as_onItemPlayS (line 18)
- IF in AcousticPopoverMeta.as_onItemSelectS (line 21)
- RETURN in AcousticPopoverMeta.as_onItemSelectS (line 22)
- IF in AcousticPopoverMeta.as_setEnableS (line 25)
- RETURN in AcousticPopoverMeta.as_setEnableS (line 26)
- IF in AcousticPopoverMeta.as_updateBtnEnabledS (line 29)
- RETURN in AcousticPopoverMeta.as_updateBtnEnabledS (line 30)

## Name references

- self in AcousticPopoverMeta.onActionStart (line 7)
- self in AcousticPopoverMeta.onSpeakerClick (line 10)
- self in AcousticPopoverMeta.as_setDataS (line 13)
- self in AcousticPopoverMeta.as_setDataS (line 14)
- data in AcousticPopoverMeta.as_setDataS (line 14)
- self in AcousticPopoverMeta.as_onItemPlayS (line 17)
- self in AcousticPopoverMeta.as_onItemPlayS (line 18)
- itemsID in AcousticPopoverMeta.as_onItemPlayS (line 18)
- self in AcousticPopoverMeta.as_onItemSelectS (line 21)
- self in AcousticPopoverMeta.as_onItemSelectS (line 22)
- itemsID in AcousticPopoverMeta.as_onItemSelectS (line 22)
- self in AcousticPopoverMeta.as_setEnableS (line 25)
- self in AcousticPopoverMeta.as_setEnableS (line 26)
- isEnable in AcousticPopoverMeta.as_setEnableS (line 26)
- self in AcousticPopoverMeta.as_updateBtnEnabledS (line 29)
- self in AcousticPopoverMeta.as_updateBtnEnabledS (line 30)
- btnId in AcousticPopoverMeta.as_updateBtnEnabledS (line 30)
- isEnabled in AcousticPopoverMeta.as_updateBtnEnabledS (line 30)
