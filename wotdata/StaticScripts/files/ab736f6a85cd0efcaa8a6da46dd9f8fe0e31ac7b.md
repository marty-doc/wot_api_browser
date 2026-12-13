# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/battle/pve_base/pve_player_lives.py
- Source type: loose
- Package: 
- SHA-1: 7f1c013908c6d8ed8cde69e944b1bbda6e6252f2
- Status: **SOURCE_PARSED**
- Module: pve_player_lives

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PvePlayerLives — class (line 7)
  - Bases: PvePlayerLivesMeta
- PvePlayerLives._populate — method (line 9)
  - Arguments: self
- PvePlayerLives._populate.teamLives — assignment (line 11)
- PvePlayerLives._dispose — method (line 17)
  - Arguments: self
- PvePlayerLives._dispose.teamLives — assignment (line 18)
- PvePlayerLives._updateRespawnInfo — method (line 24)
  - Arguments: self
- PvePlayerLives._updateRespawnInfo.teamLives — assignment (line 25)
- PvePlayerLives._updateRespawnInfo.playerVehicleID — assignment (line 28)
- PvePlayerLives._updateRespawnInfo.lives — assignment (line 29)
- PvePlayerLives._updateRespawnInfo.usedLives — assignment (line 30)
- PvePlayerLives._updateRespawnInfo.lockedLives — assignment (line 31)
- PvePlayerLives._onTeamLivesUpdated — method (line 34)
  - Arguments: self

## Imports and inheritance

- pve_player_lives -> __future__ (IMPORTS, line 2)
- pve_player_lives -> gui.Scaleform.daapi.view.meta.PvePlayerLivesMeta (IMPORTS, line 3)
- pve_player_lives -> gui.battle_control (IMPORTS, line 4)
- pve_player_lives -> TeamInfoLivesComponent (IMPORTS, line 5)
- pve_player_lives.PvePlayerLives -> PvePlayerLivesMeta (INHERITS, line 7)

## Function and method calls

- PvePlayerLives._populate -> super()._populate (line 10)
- PvePlayerLives._populate -> super (line 10)
- PvePlayerLives._populate -> TeamInfoLivesComponent.getInstance (line 11)
- PvePlayerLives._populate -> self._updateRespawnInfo (line 14)
- PvePlayerLives._dispose -> TeamInfoLivesComponent.getInstance (line 18)
- PvePlayerLives._dispose -> super()._dispose (line 21)
- PvePlayerLives._dispose -> super (line 21)
- PvePlayerLives._updateRespawnInfo -> TeamInfoLivesComponent.getInstance (line 25)
- PvePlayerLives._updateRespawnInfo -> avatar_getter.getPlayerVehicleID (line 28)
- PvePlayerLives._updateRespawnInfo -> teamLives.getLives (line 29)
- PvePlayerLives._updateRespawnInfo -> teamLives.getUsedLives (line 30)
- PvePlayerLives._updateRespawnInfo -> teamLives.getLockedLives (line 31)
- PvePlayerLives._updateRespawnInfo -> self.as_setCountLivesS (line 32)
- PvePlayerLives._onTeamLivesUpdated -> self._updateRespawnInfo (line 35)

## Attribute access

- super()._populate [LOAD] (line 10)
- TeamInfoLivesComponent.getInstance [LOAD] (line 11)
- teamLives.onTeamLivesUpdated [STORE] (line 13)
- self._onTeamLivesUpdated [LOAD] (line 13)
- self._updateRespawnInfo [LOAD] (line 14)
- TeamInfoLivesComponent.getInstance [LOAD] (line 18)
- teamLives.onTeamLivesUpdated [STORE] (line 20)
- self._onTeamLivesUpdated [LOAD] (line 20)
- super()._dispose [LOAD] (line 21)
- TeamInfoLivesComponent.getInstance [LOAD] (line 25)
- avatar_getter.getPlayerVehicleID [LOAD] (line 28)
- teamLives.getLives [LOAD] (line 29)
- teamLives.getUsedLives [LOAD] (line 30)
- teamLives.getLockedLives [LOAD] (line 31)
- self.as_setCountLivesS [LOAD] (line 32)
- self._updateRespawnInfo [LOAD] (line 35)

## Control flow and exception handling

- IF in PvePlayerLives._populate (line 12)
- AUGMENTED_ASSIGNMENT in PvePlayerLives._populate (line 13)
- RETURN in PvePlayerLives._populate (line 15)
- IF in PvePlayerLives._dispose (line 19)
- AUGMENTED_ASSIGNMENT in PvePlayerLives._dispose (line 20)
- RETURN in PvePlayerLives._dispose (line 22)
- IF in PvePlayerLives._updateRespawnInfo (line 26)
- RETURN in PvePlayerLives._updateRespawnInfo (line 27)

## Name references

- super in PvePlayerLives._populate (line 10)
- PvePlayerLives in PvePlayerLives._populate (line 10)
- self in PvePlayerLives._populate (line 10)
- TeamInfoLivesComponent in PvePlayerLives._populate (line 11)
- teamLives in PvePlayerLives._populate (line 12)
- None in PvePlayerLives._populate (line 12)
- teamLives in PvePlayerLives._populate (line 13)
- self in PvePlayerLives._populate (line 13)
- self in PvePlayerLives._populate (line 14)
- TeamInfoLivesComponent in PvePlayerLives._dispose (line 18)
- teamLives in PvePlayerLives._dispose (line 19)
- None in PvePlayerLives._dispose (line 19)
- teamLives in PvePlayerLives._dispose (line 20)
- self in PvePlayerLives._dispose (line 20)
- super in PvePlayerLives._dispose (line 21)
- PvePlayerLives in PvePlayerLives._dispose (line 21)
- self in PvePlayerLives._dispose (line 21)
- TeamInfoLivesComponent in PvePlayerLives._updateRespawnInfo (line 25)
- teamLives in PvePlayerLives._updateRespawnInfo (line 26)
- avatar_getter in PvePlayerLives._updateRespawnInfo (line 28)
- teamLives in PvePlayerLives._updateRespawnInfo (line 29)
- playerVehicleID in PvePlayerLives._updateRespawnInfo (line 29)
- teamLives in PvePlayerLives._updateRespawnInfo (line 30)
- playerVehicleID in PvePlayerLives._updateRespawnInfo (line 30)
- teamLives in PvePlayerLives._updateRespawnInfo (line 31)
- playerVehicleID in PvePlayerLives._updateRespawnInfo (line 31)
- self in PvePlayerLives._updateRespawnInfo (line 32)
- lives in PvePlayerLives._updateRespawnInfo (line 32)
- usedLives in PvePlayerLives._updateRespawnInfo (line 32)
- lockedLives in PvePlayerLives._updateRespawnInfo (line 32)
- self in PvePlayerLives._onTeamLivesUpdated (line 35)
