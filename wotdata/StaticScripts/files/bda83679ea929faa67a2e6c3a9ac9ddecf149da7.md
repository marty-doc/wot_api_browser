# Static script analysis

- Source: scripts/client/gui/impl/lobby/battle_results/submodel_presenters/battle_info.pyc
- Source type: loose
- Package: 
- SHA-1: 42831d09835dcea26dd058d4b87214f79a39b46f
- Status: **BYTECODE_DECOMPILED**
- Module: battle_info

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BattleInfoSubPresenter — class (line 11)
  - Bases: BattleResultsSubPresenter
- BattleInfoSubPresenter.getViewModelType — classmethod (line 13)
  - Arguments: cls
  - Decorators: Name(id='classmethod', ctx=Load())
- BattleInfoSubPresenter.packBattleResults — method (line 17)
  - Arguments: self; battleResults
- BattleInfoSubPresenter.packBattleResults.common — assignment (line 19)
- BattleInfoSubPresenter.packBattleResults.personal — assignment (line 20)
- BattleInfoSubPresenter.packBattleResults.teamResult — assignment (line 21)
- BattleInfoSubPresenter.packBattleResults.team — assignment (line 22)
- BattleInfoSubPresenter.packBattleResults.winnerIfDraw — assignment (line 23)
- BattleInfoSubPresenter.packBattleResults.teamResult — assignment (line 26)
- BattleInfoSubPresenter.packBattleResults.teamResult — assignment (line 28)

## Imports and inheritance

- battle_info -> typing (IMPORTS, line 2)
- battle_info -> gui.battle_results.pbs_helpers.common (IMPORTS, line 3)
- battle_info -> gui.battle_results.presenters.battle_results_sub_presenter (IMPORTS, line 4)
- battle_info -> gui.battle_results.settings (IMPORTS, line 5)
- battle_info -> gui.impl.gen.view_models.views.lobby.battle_results.random.random_battle_info_model (IMPORTS, line 6)
- battle_info -> frameworks.wulf (IMPORTS, line 8)
- battle_info -> gui.battle_results.stats_ctrl (IMPORTS, line 9)
- battle_info.BattleInfoSubPresenter -> BattleResultsSubPresenter (INHERITS, line 11)

## Function and method calls

- BattleInfoSubPresenter.packBattleResults -> reusable.getPersonalTeamResult (line 21)
- BattleInfoSubPresenter.packBattleResults -> reusable.getPersonalTeam (line 22)
- BattleInfoSubPresenter.packBattleResults -> self.getViewModel().transaction (line 29)
- BattleInfoSubPresenter.packBattleResults -> self.getViewModel (line 29)
- BattleInfoSubPresenter.packBattleResults -> model.setArenaName (line 30)
- BattleInfoSubPresenter.packBattleResults -> getArenaNameStr (line 30)
- BattleInfoSubPresenter.packBattleResults -> model.setArenaGuiType (line 31)
- BattleInfoSubPresenter.packBattleResults -> model.setBattleStartTime (line 32)
- BattleInfoSubPresenter.packBattleResults -> model.setBattleDuration (line 33)
- BattleInfoSubPresenter.packBattleResults -> model.setFinishReason (line 34)
- BattleInfoSubPresenter.packBattleResults -> getRegularFinishResultResource (line 34)
- BattleInfoSubPresenter.packBattleResults -> model.setFinishReasonKey (line 35)
- BattleInfoSubPresenter.packBattleResults -> model.setWinStatus (line 36)
- BattleInfoSubPresenter.packBattleResults -> model.setModeName (line 37)
- BattleInfoSubPresenter.packBattleResults -> reusable.common.arenaType.getGamePlayName (line 37)
- BattleInfoSubPresenter.packBattleResults -> model.setFinishReasonClarification (line 38)
- BattleInfoSubPresenter.packBattleResults -> model.setCommendationsReceived (line 39)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 7)
- battleResults.reusable [LOAD] (line 18)
- battleResults.results [LOAD] (line 18)
- _RECORD.COMMON [LOAD] (line 19)
- _RECORD.PERSONAL [LOAD] (line 20)
- reusable.getPersonalTeamResult [LOAD] (line 21)
- reusable.getPersonalTeam [LOAD] (line 22)
- reusable.personal.avatar.winnerIfDraw [LOAD] (line 23)
- reusable.personal.avatar [LOAD] (line 23)
- reusable.personal [LOAD] (line 23)
- PLAYER_TEAM_RESULT.DRAW [LOAD] (line 24)
- PLAYER_TEAM_RESULT.WIN [LOAD] (line 26)
- PLAYER_TEAM_RESULT.DEFEAT [LOAD] (line 28)
- self.getViewModel().transaction [LOAD] (line 29)
- self.getViewModel [LOAD] (line 29)
- model.setArenaName [LOAD] (line 30)
- model.setArenaGuiType [LOAD] (line 31)
- reusable.common.arenaGuiType [LOAD] (line 31)
- reusable.common [LOAD] (line 31)
- model.setBattleStartTime [LOAD] (line 32)
- model.setBattleDuration [LOAD] (line 33)
- model.setFinishReason [LOAD] (line 34)
- reusable.common.finishReason [LOAD] (line 34)
- reusable.common [LOAD] (line 34)
- model.setFinishReasonKey [LOAD] (line 35)
- reusable.common.finishReason [LOAD] (line 35)
- reusable.common [LOAD] (line 35)
- model.setWinStatus [LOAD] (line 36)
- model.setModeName [LOAD] (line 37)
- reusable.common.arenaType.getGamePlayName [LOAD] (line 37)
- reusable.common.arenaType [LOAD] (line 37)
- reusable.common [LOAD] (line 37)
- model.setFinishReasonClarification [LOAD] (line 38)
- reusable.common.finishAllPlayersLeft [LOAD] (line 38)
- reusable.common [LOAD] (line 38)
- model.setCommendationsReceived [LOAD] (line 39)
- _RECORD.PERSONAL_AVATAR [LOAD] (line 39)

## Control flow and exception handling

- IF in battle_info (line 7)
- RETURN in BattleInfoSubPresenter.getViewModelType (line 15)
- IF in BattleInfoSubPresenter.packBattleResults (line 24)
- IF in BattleInfoSubPresenter.packBattleResults (line 25)
- WITH in BattleInfoSubPresenter.packBattleResults (line 29)

## Name references

- typing in battle_info (line 7)
- RandomBattleInfoModel in BattleInfoSubPresenter.getViewModelType (line 15)
- battleResults in BattleInfoSubPresenter.packBattleResults (line 18)
- battleResults in BattleInfoSubPresenter.packBattleResults (line 18)
- results in BattleInfoSubPresenter.packBattleResults (line 19)
- _RECORD in BattleInfoSubPresenter.packBattleResults (line 19)
- results in BattleInfoSubPresenter.packBattleResults (line 20)
- _RECORD in BattleInfoSubPresenter.packBattleResults (line 20)
- reusable in BattleInfoSubPresenter.packBattleResults (line 21)
- reusable in BattleInfoSubPresenter.packBattleResults (line 22)
- reusable in BattleInfoSubPresenter.packBattleResults (line 23)
- teamResult in BattleInfoSubPresenter.packBattleResults (line 24)
- PLAYER_TEAM_RESULT in BattleInfoSubPresenter.packBattleResults (line 24)
- winnerIfDraw in BattleInfoSubPresenter.packBattleResults (line 24)
- team in BattleInfoSubPresenter.packBattleResults (line 25)
- winnerIfDraw in BattleInfoSubPresenter.packBattleResults (line 25)
- PLAYER_TEAM_RESULT in BattleInfoSubPresenter.packBattleResults (line 26)
- PLAYER_TEAM_RESULT in BattleInfoSubPresenter.packBattleResults (line 28)
- self in BattleInfoSubPresenter.packBattleResults (line 29)
- model in BattleInfoSubPresenter.packBattleResults (line 30)
- getArenaNameStr in BattleInfoSubPresenter.packBattleResults (line 30)
- reusable in BattleInfoSubPresenter.packBattleResults (line 30)
- model in BattleInfoSubPresenter.packBattleResults (line 31)
- reusable in BattleInfoSubPresenter.packBattleResults (line 31)
- model in BattleInfoSubPresenter.packBattleResults (line 32)
- common in BattleInfoSubPresenter.packBattleResults (line 32)
- model in BattleInfoSubPresenter.packBattleResults (line 33)
- common in BattleInfoSubPresenter.packBattleResults (line 33)
- model in BattleInfoSubPresenter.packBattleResults (line 34)
- getRegularFinishResultResource in BattleInfoSubPresenter.packBattleResults (line 34)
- reusable in BattleInfoSubPresenter.packBattleResults (line 34)
- teamResult in BattleInfoSubPresenter.packBattleResults (line 34)
- model in BattleInfoSubPresenter.packBattleResults (line 35)
- reusable in BattleInfoSubPresenter.packBattleResults (line 35)
- model in BattleInfoSubPresenter.packBattleResults (line 36)
- teamResult in BattleInfoSubPresenter.packBattleResults (line 36)
- model in BattleInfoSubPresenter.packBattleResults (line 37)
- reusable in BattleInfoSubPresenter.packBattleResults (line 37)
- model in BattleInfoSubPresenter.packBattleResults (line 38)
- reusable in BattleInfoSubPresenter.packBattleResults (line 38)
- model in BattleInfoSubPresenter.packBattleResults (line 39)
- personal in BattleInfoSubPresenter.packBattleResults (line 39)
- _RECORD in BattleInfoSubPresenter.packBattleResults (line 39)
