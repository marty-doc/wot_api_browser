# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/PlayersPanelMeta.pyc
- Source type: loose
- Package: 
- SHA-1: a83a1b737a57e56e02ec47494a9ed01660419918
- Status: **BYTECODE_DECOMPILED**
- Module: PlayersPanelMeta

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PlayersPanelMeta — class (line 4)
  - Bases: StatsBase
- PlayersPanelMeta.tryToSetPanelModeByMouse — method (line 6)
  - Arguments: self; panelMode
- PlayersPanelMeta.switchToOtherPlayer — method (line 9)
  - Arguments: self; vehicleID
- PlayersPanelMeta.as_setPanelModeS — method (line 12)
  - Arguments: self; value
- PlayersPanelMeta.as_setChatCommandsVisibilityS — method (line 16)
  - Arguments: self; value
- PlayersPanelMeta.as_setPlayerHPS — method (line 20)
  - Arguments: self; isAlly; index; percent
- PlayersPanelMeta.as_setOverrideExInfoS — method (line 24)
  - Arguments: self; exOverrideInfo
- PlayersPanelMeta.as_setPanelHPBarVisibilityStateS — method (line 28)
  - Arguments: self; value

## Imports and inheritance

- PlayersPanelMeta -> gui.Scaleform.daapi.view.battle.shared.base_stats (IMPORTS, line 2)
- PlayersPanelMeta.PlayersPanelMeta -> StatsBase (INHERITS, line 4)

## Function and method calls

- PlayersPanelMeta.tryToSetPanelModeByMouse -> self._printOverrideError (line 7)
- PlayersPanelMeta.switchToOtherPlayer -> self._printOverrideError (line 10)
- PlayersPanelMeta.as_setPanelModeS -> self._isDAAPIInited (line 13)
- PlayersPanelMeta.as_setPanelModeS -> self.flashObject.as_setPanelMode (line 14)
- PlayersPanelMeta.as_setChatCommandsVisibilityS -> self._isDAAPIInited (line 17)
- PlayersPanelMeta.as_setChatCommandsVisibilityS -> self.flashObject.as_setChatCommandsVisibility (line 18)
- PlayersPanelMeta.as_setPlayerHPS -> self._isDAAPIInited (line 21)
- PlayersPanelMeta.as_setPlayerHPS -> self.flashObject.as_setPlayerHP (line 22)
- PlayersPanelMeta.as_setOverrideExInfoS -> self._isDAAPIInited (line 25)
- PlayersPanelMeta.as_setOverrideExInfoS -> self.flashObject.as_setOverrideExInfo (line 26)
- PlayersPanelMeta.as_setPanelHPBarVisibilityStateS -> self._isDAAPIInited (line 29)
- PlayersPanelMeta.as_setPanelHPBarVisibilityStateS -> self.flashObject.as_setPanelHPBarVisibilityState (line 30)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._printOverrideError [LOAD] (line 10)
- self._isDAAPIInited [LOAD] (line 13)
- self.flashObject.as_setPanelMode [LOAD] (line 14)
- self.flashObject [LOAD] (line 14)
- self._isDAAPIInited [LOAD] (line 17)
- self.flashObject.as_setChatCommandsVisibility [LOAD] (line 18)
- self.flashObject [LOAD] (line 18)
- self._isDAAPIInited [LOAD] (line 21)
- self.flashObject.as_setPlayerHP [LOAD] (line 22)
- self.flashObject [LOAD] (line 22)
- self._isDAAPIInited [LOAD] (line 25)
- self.flashObject.as_setOverrideExInfo [LOAD] (line 26)
- self.flashObject [LOAD] (line 26)
- self._isDAAPIInited [LOAD] (line 29)
- self.flashObject.as_setPanelHPBarVisibilityState [LOAD] (line 30)
- self.flashObject [LOAD] (line 30)

## Control flow and exception handling

- IF in PlayersPanelMeta.as_setPanelModeS (line 13)
- RETURN in PlayersPanelMeta.as_setPanelModeS (line 14)
- IF in PlayersPanelMeta.as_setChatCommandsVisibilityS (line 17)
- RETURN in PlayersPanelMeta.as_setChatCommandsVisibilityS (line 18)
- IF in PlayersPanelMeta.as_setPlayerHPS (line 21)
- RETURN in PlayersPanelMeta.as_setPlayerHPS (line 22)
- IF in PlayersPanelMeta.as_setOverrideExInfoS (line 25)
- RETURN in PlayersPanelMeta.as_setOverrideExInfoS (line 26)
- IF in PlayersPanelMeta.as_setPanelHPBarVisibilityStateS (line 29)
- RETURN in PlayersPanelMeta.as_setPanelHPBarVisibilityStateS (line 30)

## Name references

- self in PlayersPanelMeta.tryToSetPanelModeByMouse (line 7)
- self in PlayersPanelMeta.switchToOtherPlayer (line 10)
- self in PlayersPanelMeta.as_setPanelModeS (line 13)
- self in PlayersPanelMeta.as_setPanelModeS (line 14)
- value in PlayersPanelMeta.as_setPanelModeS (line 14)
- self in PlayersPanelMeta.as_setChatCommandsVisibilityS (line 17)
- self in PlayersPanelMeta.as_setChatCommandsVisibilityS (line 18)
- value in PlayersPanelMeta.as_setChatCommandsVisibilityS (line 18)
- self in PlayersPanelMeta.as_setPlayerHPS (line 21)
- self in PlayersPanelMeta.as_setPlayerHPS (line 22)
- isAlly in PlayersPanelMeta.as_setPlayerHPS (line 22)
- index in PlayersPanelMeta.as_setPlayerHPS (line 22)
- percent in PlayersPanelMeta.as_setPlayerHPS (line 22)
- self in PlayersPanelMeta.as_setOverrideExInfoS (line 25)
- self in PlayersPanelMeta.as_setOverrideExInfoS (line 26)
- exOverrideInfo in PlayersPanelMeta.as_setOverrideExInfoS (line 26)
- self in PlayersPanelMeta.as_setPanelHPBarVisibilityStateS (line 29)
- self in PlayersPanelMeta.as_setPanelHPBarVisibilityStateS (line 30)
- value in PlayersPanelMeta.as_setPanelHPBarVisibilityStateS (line 30)
