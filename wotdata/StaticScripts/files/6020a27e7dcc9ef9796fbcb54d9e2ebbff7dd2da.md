# Static script analysis

- Source: scripts/client/gui/impl/lobby/battle_results/random_packers.py
- Source type: loose
- Package: 
- SHA-1: 2dc9280ea6d57b7a76f7002056396c52d5dc1938
- Status: **SOURCE_PARSED**
- Module: random_packers

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- RandomPlayerInfo — class (line 14)
  - Bases: PlayerInfo
- RandomPlayerInfo.__slots__ — assignment (line 15)
- RandomPlayerInfo.packModel — classmethod (line 17)
  - Arguments: cls; model; battleResults; vehicleSumInfo
  - Decorators: Name(id='classmethod', ctx=Load())
- RandomPlayerInfo.packModel.personalInfo — assignment (line 20)
- RandomPlayerInfo._packAccountInfo — classmethod (line 24)
  - Arguments: cls; model; battleResults; vehicleSumInfo
  - Decorators: Name(id='classmethod', ctx=Load())
- RandomUserStatus — class (line 30)
  - Bases: UserStatus
- RandomUserStatus._USER_INFO_PACKER — assignment (line 31)
- RandomTeamEfficiency — class (line 34)
  - Bases: TeamStats
- RandomTeamEfficiency._PLAYER_MODEL_CLS — assignment (line 35)
- RandomTeamEfficiency._PLAYER_INFO_PACKER — assignment (line 36)
- RandomTeamEfficiency.packModel — classmethod (line 38)
  - Arguments: cls; model; battleResults
  - Decorators: Name(id='classmethod', ctx=Load())
- RandomTeamEfficiency._packSortingParams — classmethod (line 45)
  - Arguments: cls; model; battleResults
  - Decorators: Name(id='classmethod', ctx=Load())
- RandomTeamEfficiency._packSortingParams.reusable — assignment (line 47)
- RandomTeamEfficiency._packSortingParams.bonusType — assignment (line 48)
- RandomTeamEfficiency._packSortingParams.sortingKey — assignment (line 49)
- RandomTeamEfficiency._packSortingParams.randomColumnValues — assignment (line 51)

## Imports and inheritance

- random_packers -> typing (IMPORTS, line 2)
- random_packers -> gui.battle_results (IMPORTS, line 3)
- random_packers -> gui.battle_results.presenters.packers.team.team_stats_packer (IMPORTS, line 4)
- random_packers -> gui.battle_results.presenters.packers.user_info (IMPORTS, line 5)
- random_packers -> gui.impl.gen.view_models.views.lobby.battle_results.random.random_player_model (IMPORTS, line 6)
- random_packers -> gui.impl.gen.view_models.views.lobby.battle_results.random.random_team_stats_model (IMPORTS, line 7)
- random_packers -> gui.impl.gen.view_models.views.lobby.battle_results.team_stats_model (IMPORTS, line 8)
- random_packers -> gui.shared.system_factory (IMPORTS, line 9)
- random_packers -> gui.battle_results.stats_ctrl (IMPORTS, line 11)
- random_packers -> gui.impl.gen.view_models.views.lobby.battle_results.random.random_team_stats_model (IMPORTS, line 12)
- random_packers.RandomPlayerInfo -> PlayerInfo (INHERITS, line 14)
- random_packers.RandomUserStatus -> UserStatus (INHERITS, line 30)
- random_packers.RandomTeamEfficiency -> TeamStats (INHERITS, line 34)

## Function and method calls

- RandomPlayerInfo.packModel -> super().packModel (line 19)
- RandomPlayerInfo.packModel -> super (line 19)
- RandomPlayerInfo.packModel -> battleResults.reusable.getPlayerInfo (line 20)
- RandomPlayerInfo.packModel -> model.setPrebattleID (line 21)
- RandomPlayerInfo.packModel -> TeamAchievementsPacker.packModel (line 22)
- RandomPlayerInfo.packModel -> model.getAchievements (line 22)
- RandomPlayerInfo._packAccountInfo -> AccountInfo.packFullUserNames (line 26)
- RandomPlayerInfo._packAccountInfo -> RandomUserStatus.packUserStatus (line 27)
- RandomTeamEfficiency.packModel -> battleResults.reusable.getBiDirectionTeamsIterator (line 40)
- RandomTeamEfficiency.packModel -> cls._packTeam (line 41)
- RandomTeamEfficiency.packModel -> model.getAllies (line 41)
- RandomTeamEfficiency.packModel -> cls._packTeam (line 42)
- RandomTeamEfficiency.packModel -> model.getEnemies (line 42)
- RandomTeamEfficiency.packModel -> cls._packSortingParams (line 43)
- RandomTeamEfficiency._packSortingParams -> collectBattleResultsStatsSorting().get (line 49)
- RandomTeamEfficiency._packSortingParams -> collectBattleResultsStatsSorting (line 49)
- RandomTeamEfficiency._packSortingParams -> stored_sorting.readStatsSorting (line 50)
- RandomTeamEfficiency._packSortingParams -> model.setSortingOrder (line 52)
- RandomTeamEfficiency._packSortingParams -> SortingOrder (line 52)
- RandomTeamEfficiency._packSortingParams -> model.setSortingColumn (line 53)
- RandomTeamEfficiency._packSortingParams -> RandomColumnType (line 53)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 10)
- super().packModel [LOAD] (line 19)
- battleResults.reusable.getPlayerInfo [LOAD] (line 20)
- battleResults.reusable [LOAD] (line 20)
- model.setPrebattleID [LOAD] (line 21)
- personalInfo.squadIndex [LOAD] (line 21)
- personalInfo.prebattleID [LOAD] (line 21)
- TeamAchievementsPacker.packModel [LOAD] (line 22)
- model.getAchievements [LOAD] (line 22)
- AccountInfo.packFullUserNames [LOAD] (line 26)
- model.userNames [LOAD] (line 26)
- RandomUserStatus.packUserStatus [LOAD] (line 27)
- model.userStatus [LOAD] (line 27)
- battleResults.reusable.getBiDirectionTeamsIterator [LOAD] (line 40)
- battleResults.reusable [LOAD] (line 40)
- battleResults.results [LOAD] (line 40)
- cls._packTeam [LOAD] (line 41)
- model.getAllies [LOAD] (line 41)
- cls._packTeam [LOAD] (line 42)
- model.getEnemies [LOAD] (line 42)
- cls._packSortingParams [LOAD] (line 43)
- battleResults.reusable [LOAD] (line 47)
- reusable.common.arenaBonusType [LOAD] (line 48)
- reusable.common [LOAD] (line 48)
- collectBattleResultsStatsSorting().get [LOAD] (line 49)
- stored_sorting.readStatsSorting [LOAD] (line 50)
- item.value [LOAD] (line 51)
- model.setSortingOrder [LOAD] (line 52)
- model.setSortingColumn [LOAD] (line 53)
- RandomColumnType.VEHICLE [LOAD] (line 53)

## Control flow and exception handling

- IF in random_packers (line 10)

## Name references

- typing in random_packers (line 10)
- super in RandomPlayerInfo.packModel (line 19)
- RandomPlayerInfo in RandomPlayerInfo.packModel (line 19)
- cls in RandomPlayerInfo.packModel (line 19)
- model in RandomPlayerInfo.packModel (line 19)
- battleResults in RandomPlayerInfo.packModel (line 19)
- vehicleSumInfo in RandomPlayerInfo.packModel (line 19)
- battleResults in RandomPlayerInfo.packModel (line 20)
- model in RandomPlayerInfo.packModel (line 21)
- personalInfo in RandomPlayerInfo.packModel (line 21)
- personalInfo in RandomPlayerInfo.packModel (line 21)
- TeamAchievementsPacker in RandomPlayerInfo.packModel (line 22)
- model in RandomPlayerInfo.packModel (line 22)
- vehicleSumInfo in RandomPlayerInfo.packModel (line 22)
- battleResults in RandomPlayerInfo.packModel (line 22)
- AccountInfo in RandomPlayerInfo._packAccountInfo (line 26)
- model in RandomPlayerInfo._packAccountInfo (line 26)
- vehicleSumInfo in RandomPlayerInfo._packAccountInfo (line 26)
- battleResults in RandomPlayerInfo._packAccountInfo (line 26)
- RandomUserStatus in RandomPlayerInfo._packAccountInfo (line 27)
- model in RandomPlayerInfo._packAccountInfo (line 27)
- battleResults in RandomPlayerInfo._packAccountInfo (line 27)
- vehicleSumInfo in RandomPlayerInfo._packAccountInfo (line 27)
- AccountInfo in RandomUserStatus (line 31)
- RandomPlayerModel in RandomTeamEfficiency (line 35)
- RandomPlayerInfo in RandomTeamEfficiency (line 36)
- battleResults in RandomTeamEfficiency.packModel (line 40)
- battleResults in RandomTeamEfficiency.packModel (line 40)
- cls in RandomTeamEfficiency.packModel (line 41)
- model in RandomTeamEfficiency.packModel (line 41)
- allies in RandomTeamEfficiency.packModel (line 41)
- battleResults in RandomTeamEfficiency.packModel (line 41)
- cls in RandomTeamEfficiency.packModel (line 42)
- model in RandomTeamEfficiency.packModel (line 42)
- enemies in RandomTeamEfficiency.packModel (line 42)
- battleResults in RandomTeamEfficiency.packModel (line 42)
- cls in RandomTeamEfficiency.packModel (line 43)
- model in RandomTeamEfficiency.packModel (line 43)
- battleResults in RandomTeamEfficiency.packModel (line 43)
- battleResults in RandomTeamEfficiency._packSortingParams (line 47)
- reusable in RandomTeamEfficiency._packSortingParams (line 48)
- collectBattleResultsStatsSorting in RandomTeamEfficiency._packSortingParams (line 49)
- bonusType in RandomTeamEfficiency._packSortingParams (line 49)
- stored_sorting in RandomTeamEfficiency._packSortingParams (line 50)
- sortingKey in RandomTeamEfficiency._packSortingParams (line 50)
- item in RandomTeamEfficiency._packSortingParams (line 51)
- RandomColumnType in RandomTeamEfficiency._packSortingParams (line 51)
- model in RandomTeamEfficiency._packSortingParams (line 52)
- SortingOrder in RandomTeamEfficiency._packSortingParams (line 52)
- sortingOrder in RandomTeamEfficiency._packSortingParams (line 52)
- model in RandomTeamEfficiency._packSortingParams (line 53)
- column in RandomTeamEfficiency._packSortingParams (line 53)
- randomColumnValues in RandomTeamEfficiency._packSortingParams (line 53)
- RandomColumnType in RandomTeamEfficiency._packSortingParams (line 53)
- column in RandomTeamEfficiency._packSortingParams (line 53)
- RandomColumnType in RandomTeamEfficiency._packSortingParams (line 53)
