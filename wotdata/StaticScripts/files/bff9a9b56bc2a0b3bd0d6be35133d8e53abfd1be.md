# Static script analysis

- Source: scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_loading.py
- Source type: loose
- Package: 
- SHA-1: 3ce806c709857ea476cf38cba8b94b024b1b6a76
- Status: **SOURCE_PARSED**
- Module: frontline_battle_loading

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- FrontlineEpicBattleLoading — class (line 7)
  - Bases: BattleLoading
- FrontlineEpicBattleLoading.lobbyContext — assignment (line 8)
- FrontlineEpicBattleLoading._getBattlesCount — method (line 10)
  - Arguments: self

## Imports and inheritance

- frontline_battle_loading -> __future__ (IMPORTS, line 2)
- frontline_battle_loading -> gui.Scaleform.daapi.view.battle.shared.battle_loading (IMPORTS, line 3)
- frontline_battle_loading -> helpers (IMPORTS, line 4)
- frontline_battle_loading -> skeletons.gui.lobby_context (IMPORTS, line 5)
- frontline_battle_loading.FrontlineEpicBattleLoading -> BattleLoading (INHERITS, line 7)

## Function and method calls

- FrontlineEpicBattleLoading -> dependency.descriptor (line 8)
- FrontlineEpicBattleLoading._getBattlesCount -> self.lobbyContext.getEpicBattlesCount (line 11)

## Attribute access

- dependency.descriptor [LOAD] (line 8)
- self.lobbyContext.getEpicBattlesCount [LOAD] (line 11)
- self.lobbyContext [LOAD] (line 11)

## Control flow and exception handling

- RETURN in FrontlineEpicBattleLoading._getBattlesCount (line 11)

## Name references

- dependency in FrontlineEpicBattleLoading (line 8)
- ILobbyContext in FrontlineEpicBattleLoading (line 8)
- self in FrontlineEpicBattleLoading._getBattlesCount (line 11)
