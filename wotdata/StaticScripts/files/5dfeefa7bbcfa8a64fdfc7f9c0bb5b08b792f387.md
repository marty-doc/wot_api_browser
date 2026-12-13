# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/EpicRandomPlayersPanelMeta.pyc
- Source type: loose
- Package: 
- SHA-1: 914d0832ec3511e43f606af9d414de47285dc18b
- Status: **BYTECODE_DECOMPILED**
- Module: EpicRandomPlayersPanelMeta

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- EpicRandomPlayersPanelMeta — class (line 4)
  - Bases: PlayersPanel
- EpicRandomPlayersPanelMeta.focusedColumnChanged — method (line 6)
  - Arguments: self; value
- EpicRandomPlayersPanelMeta.as_setPlayersSwitchingAllowedS — method (line 9)
  - Arguments: self; isAllowed

## Imports and inheritance

- EpicRandomPlayersPanelMeta -> gui.Scaleform.daapi.view.battle.classic.players_panel (IMPORTS, line 2)
- EpicRandomPlayersPanelMeta.EpicRandomPlayersPanelMeta -> PlayersPanel (INHERITS, line 4)

## Function and method calls

- EpicRandomPlayersPanelMeta.focusedColumnChanged -> self._printOverrideError (line 7)
- EpicRandomPlayersPanelMeta.as_setPlayersSwitchingAllowedS -> self._isDAAPIInited (line 10)
- EpicRandomPlayersPanelMeta.as_setPlayersSwitchingAllowedS -> self.flashObject.as_setPlayersSwitchingAllowed (line 11)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._isDAAPIInited [LOAD] (line 10)
- self.flashObject.as_setPlayersSwitchingAllowed [LOAD] (line 11)
- self.flashObject [LOAD] (line 11)

## Control flow and exception handling

- IF in EpicRandomPlayersPanelMeta.as_setPlayersSwitchingAllowedS (line 10)
- RETURN in EpicRandomPlayersPanelMeta.as_setPlayersSwitchingAllowedS (line 11)

## Name references

- self in EpicRandomPlayersPanelMeta.focusedColumnChanged (line 7)
- self in EpicRandomPlayersPanelMeta.as_setPlayersSwitchingAllowedS (line 10)
- self in EpicRandomPlayersPanelMeta.as_setPlayersSwitchingAllowedS (line 11)
- isAllowed in EpicRandomPlayersPanelMeta.as_setPlayersSwitchingAllowedS (line 11)
