# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/BattleSessionWindowMeta.pyc
- Source type: loose
- Package: 
- SHA-1: cfc0d13de1f39f29a1bf8790580898ab79b6b430
- Status: **BYTECODE_DECOMPILED**
- Module: BattleSessionWindowMeta

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BattleSessionWindowMeta — class (line 4)
  - Bases: PrebattleWindow
- BattleSessionWindowMeta.requestToAssignMember — method (line 6)
  - Arguments: self; accId
- BattleSessionWindowMeta.requestToUnassignMember — method (line 9)
  - Arguments: self; accId
- BattleSessionWindowMeta.canMoveToAssigned — method (line 12)
  - Arguments: self; accId
- BattleSessionWindowMeta.canMoveToUnassigned — method (line 15)
  - Arguments: self; accId
- BattleSessionWindowMeta.setSelectedFilter — method (line 18)
  - Arguments: self; value
- BattleSessionWindowMeta.onCantMoveS — method (line 21)
  - Arguments: self; accId
- BattleSessionWindowMeta.as_setStartTimeS — method (line 24)
  - Arguments: self; value
- BattleSessionWindowMeta.as_setTotalPlayersCountS — method (line 28)
  - Arguments: self; value
- BattleSessionWindowMeta.as_setInfoS — method (line 32)
  - Arguments: self; isTurnamentBattle; wins; map; firstTeam; secondTeam; count; description; comment; unitLetter; vehicleLevel; teamIndex
- BattleSessionWindowMeta.as_setWinnerIfDrawS — method (line 36)
  - Arguments: self; value
  - Defaults: Num(n=0)
- BattleSessionWindowMeta.as_setNationsLimitsS — method (line 40)
  - Arguments: self; nations
- BattleSessionWindowMeta.as_setClassesLimitsS — method (line 44)
  - Arguments: self; vehicleLevels; classesLimitsAreIdentical
- BattleSessionWindowMeta.as_setCommonLimitsS — method (line 48)
  - Arguments: self; teamLevel; maxPlayers
- BattleSessionWindowMeta.as_setPlayersCountTextS — method (line 52)
  - Arguments: self; playersCountText
- BattleSessionWindowMeta.as_setFiltersS — method (line 56)
  - Arguments: self; data; selectedIndex

## Imports and inheritance

- BattleSessionWindowMeta -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow (IMPORTS, line 2)
- BattleSessionWindowMeta.BattleSessionWindowMeta -> PrebattleWindow (INHERITS, line 4)

## Function and method calls

- BattleSessionWindowMeta.requestToAssignMember -> self._printOverrideError (line 7)
- BattleSessionWindowMeta.requestToUnassignMember -> self._printOverrideError (line 10)
- BattleSessionWindowMeta.canMoveToAssigned -> self._printOverrideError (line 13)
- BattleSessionWindowMeta.canMoveToUnassigned -> self._printOverrideError (line 16)
- BattleSessionWindowMeta.setSelectedFilter -> self._printOverrideError (line 19)
- BattleSessionWindowMeta.onCantMoveS -> self._printOverrideError (line 22)
- BattleSessionWindowMeta.as_setStartTimeS -> self._isDAAPIInited (line 25)
- BattleSessionWindowMeta.as_setStartTimeS -> self.flashObject.as_setStartTime (line 26)
- BattleSessionWindowMeta.as_setTotalPlayersCountS -> self._isDAAPIInited (line 29)
- BattleSessionWindowMeta.as_setTotalPlayersCountS -> self.flashObject.as_setTotalPlayersCount (line 30)
- BattleSessionWindowMeta.as_setInfoS -> self._isDAAPIInited (line 33)
- BattleSessionWindowMeta.as_setInfoS -> self.flashObject.as_setInfo (line 34)
- BattleSessionWindowMeta.as_setWinnerIfDrawS -> self._isDAAPIInited (line 37)
- BattleSessionWindowMeta.as_setWinnerIfDrawS -> self.flashObject.as_setWinnerIfDraw (line 38)
- BattleSessionWindowMeta.as_setNationsLimitsS -> self._isDAAPIInited (line 41)
- BattleSessionWindowMeta.as_setNationsLimitsS -> self.flashObject.as_setNationsLimits (line 42)
- BattleSessionWindowMeta.as_setClassesLimitsS -> self._isDAAPIInited (line 45)
- BattleSessionWindowMeta.as_setClassesLimitsS -> self.flashObject.as_setClassesLimits (line 46)
- BattleSessionWindowMeta.as_setCommonLimitsS -> self._isDAAPIInited (line 49)
- BattleSessionWindowMeta.as_setCommonLimitsS -> self.flashObject.as_setCommonLimits (line 50)
- BattleSessionWindowMeta.as_setPlayersCountTextS -> self._isDAAPIInited (line 53)
- BattleSessionWindowMeta.as_setPlayersCountTextS -> self.flashObject.as_setPlayersCountText (line 54)
- BattleSessionWindowMeta.as_setFiltersS -> self._isDAAPIInited (line 57)
- BattleSessionWindowMeta.as_setFiltersS -> self.flashObject.as_setFilters (line 58)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._printOverrideError [LOAD] (line 10)
- self._printOverrideError [LOAD] (line 13)
- self._printOverrideError [LOAD] (line 16)
- self._printOverrideError [LOAD] (line 19)
- self._printOverrideError [LOAD] (line 22)
- self._isDAAPIInited [LOAD] (line 25)
- self.flashObject.as_setStartTime [LOAD] (line 26)
- self.flashObject [LOAD] (line 26)
- self._isDAAPIInited [LOAD] (line 29)
- self.flashObject.as_setTotalPlayersCount [LOAD] (line 30)
- self.flashObject [LOAD] (line 30)
- self._isDAAPIInited [LOAD] (line 33)
- self.flashObject.as_setInfo [LOAD] (line 34)
- self.flashObject [LOAD] (line 34)
- self._isDAAPIInited [LOAD] (line 37)
- self.flashObject.as_setWinnerIfDraw [LOAD] (line 38)
- self.flashObject [LOAD] (line 38)
- self._isDAAPIInited [LOAD] (line 41)
- self.flashObject.as_setNationsLimits [LOAD] (line 42)
- self.flashObject [LOAD] (line 42)
- self._isDAAPIInited [LOAD] (line 45)
- self.flashObject.as_setClassesLimits [LOAD] (line 46)
- self.flashObject [LOAD] (line 46)
- self._isDAAPIInited [LOAD] (line 49)
- self.flashObject.as_setCommonLimits [LOAD] (line 50)
- self.flashObject [LOAD] (line 50)
- self._isDAAPIInited [LOAD] (line 53)
- self.flashObject.as_setPlayersCountText [LOAD] (line 54)
- self.flashObject [LOAD] (line 54)
- self._isDAAPIInited [LOAD] (line 57)
- self.flashObject.as_setFilters [LOAD] (line 58)
- self.flashObject [LOAD] (line 58)

## Control flow and exception handling

- IF in BattleSessionWindowMeta.as_setStartTimeS (line 25)
- RETURN in BattleSessionWindowMeta.as_setStartTimeS (line 26)
- IF in BattleSessionWindowMeta.as_setTotalPlayersCountS (line 29)
- RETURN in BattleSessionWindowMeta.as_setTotalPlayersCountS (line 30)
- IF in BattleSessionWindowMeta.as_setInfoS (line 33)
- RETURN in BattleSessionWindowMeta.as_setInfoS (line 34)
- IF in BattleSessionWindowMeta.as_setWinnerIfDrawS (line 37)
- RETURN in BattleSessionWindowMeta.as_setWinnerIfDrawS (line 38)
- IF in BattleSessionWindowMeta.as_setNationsLimitsS (line 41)
- RETURN in BattleSessionWindowMeta.as_setNationsLimitsS (line 42)
- IF in BattleSessionWindowMeta.as_setClassesLimitsS (line 45)
- RETURN in BattleSessionWindowMeta.as_setClassesLimitsS (line 46)
- IF in BattleSessionWindowMeta.as_setCommonLimitsS (line 49)
- RETURN in BattleSessionWindowMeta.as_setCommonLimitsS (line 50)
- IF in BattleSessionWindowMeta.as_setPlayersCountTextS (line 53)
- RETURN in BattleSessionWindowMeta.as_setPlayersCountTextS (line 54)
- IF in BattleSessionWindowMeta.as_setFiltersS (line 57)
- RETURN in BattleSessionWindowMeta.as_setFiltersS (line 58)

## Name references

- self in BattleSessionWindowMeta.requestToAssignMember (line 7)
- self in BattleSessionWindowMeta.requestToUnassignMember (line 10)
- self in BattleSessionWindowMeta.canMoveToAssigned (line 13)
- self in BattleSessionWindowMeta.canMoveToUnassigned (line 16)
- self in BattleSessionWindowMeta.setSelectedFilter (line 19)
- self in BattleSessionWindowMeta.onCantMoveS (line 22)
- self in BattleSessionWindowMeta.as_setStartTimeS (line 25)
- self in BattleSessionWindowMeta.as_setStartTimeS (line 26)
- value in BattleSessionWindowMeta.as_setStartTimeS (line 26)
- self in BattleSessionWindowMeta.as_setTotalPlayersCountS (line 29)
- self in BattleSessionWindowMeta.as_setTotalPlayersCountS (line 30)
- value in BattleSessionWindowMeta.as_setTotalPlayersCountS (line 30)
- self in BattleSessionWindowMeta.as_setInfoS (line 33)
- self in BattleSessionWindowMeta.as_setInfoS (line 34)
- isTurnamentBattle in BattleSessionWindowMeta.as_setInfoS (line 34)
- wins in BattleSessionWindowMeta.as_setInfoS (line 34)
- map in BattleSessionWindowMeta.as_setInfoS (line 34)
- firstTeam in BattleSessionWindowMeta.as_setInfoS (line 34)
- secondTeam in BattleSessionWindowMeta.as_setInfoS (line 34)
- count in BattleSessionWindowMeta.as_setInfoS (line 34)
- description in BattleSessionWindowMeta.as_setInfoS (line 34)
- comment in BattleSessionWindowMeta.as_setInfoS (line 34)
- unitLetter in BattleSessionWindowMeta.as_setInfoS (line 34)
- vehicleLevel in BattleSessionWindowMeta.as_setInfoS (line 34)
- teamIndex in BattleSessionWindowMeta.as_setInfoS (line 34)
- self in BattleSessionWindowMeta.as_setWinnerIfDrawS (line 37)
- self in BattleSessionWindowMeta.as_setWinnerIfDrawS (line 38)
- value in BattleSessionWindowMeta.as_setWinnerIfDrawS (line 38)
- self in BattleSessionWindowMeta.as_setNationsLimitsS (line 41)
- self in BattleSessionWindowMeta.as_setNationsLimitsS (line 42)
- nations in BattleSessionWindowMeta.as_setNationsLimitsS (line 42)
- self in BattleSessionWindowMeta.as_setClassesLimitsS (line 45)
- self in BattleSessionWindowMeta.as_setClassesLimitsS (line 46)
- vehicleLevels in BattleSessionWindowMeta.as_setClassesLimitsS (line 46)
- classesLimitsAreIdentical in BattleSessionWindowMeta.as_setClassesLimitsS (line 46)
- self in BattleSessionWindowMeta.as_setCommonLimitsS (line 49)
- self in BattleSessionWindowMeta.as_setCommonLimitsS (line 50)
- teamLevel in BattleSessionWindowMeta.as_setCommonLimitsS (line 50)
- maxPlayers in BattleSessionWindowMeta.as_setCommonLimitsS (line 50)
- self in BattleSessionWindowMeta.as_setPlayersCountTextS (line 53)
- self in BattleSessionWindowMeta.as_setPlayersCountTextS (line 54)
- playersCountText in BattleSessionWindowMeta.as_setPlayersCountTextS (line 54)
- self in BattleSessionWindowMeta.as_setFiltersS (line 57)
- self in BattleSessionWindowMeta.as_setFiltersS (line 58)
- data in BattleSessionWindowMeta.as_setFiltersS (line 58)
- selectedIndex in BattleSessionWindowMeta.as_setFiltersS (line 58)
