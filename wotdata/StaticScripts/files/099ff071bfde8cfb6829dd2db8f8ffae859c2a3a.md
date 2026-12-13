# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/after_battle_reward_view_helpers.pyc
- Source type: loose
- Package: 
- SHA-1: 653c194739bdc9ba96352c02da12fde5c53689ed
- Status: **BYTECODE_DECOMPILED**
- Module: after_battle_reward_view_helpers

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _logger — assignment (line 11)
- ProgressionLevelIconVO — assignment (line 12)
- getQuestBonuses — function (line 14)
  - Arguments: questsProgressData; questIDs; currentLevelQuestID; eventsCache
  - Defaults: Name(id='None', ctx=Load())
  - Decorators: Call(func=Attribute(value=Name(id='dependency', ctx=Load()), attr='replace_none_kwargs', ctx=Load()), args=[], keywords=[keyword(arg='eventsCache', value=Name(id='IEventsCache', ctx=Load()))], starargs=None, kwargs=None)
- getQuestBonuses.allQuests — assignment (line 16)
- getQuestBonuses.currentLevelQuest — assignment (line 17)
- getQuestBonuses.bonuses — assignment (line 18)
- getFinishBadgeBonuses — function (line 28)
  - Arguments: questsProgressData; finishQuestID; eventsCache; itemsCache
  - Defaults: Name(id='None', ctx=Load()); Name(id='None', ctx=Load())
  - Decorators: Call(func=Attribute(value=Name(id='dependency', ctx=Load()), attr='replace_none_kwargs', ctx=Load()), args=[], keywords=[keyword(arg='eventsCache', value=Name(id='IEventsCache', ctx=Load())), keyword(arg='itemsCache', value=Name(id='IItemsCache', ctx=Load()))], starargs=None, kwargs=None)
- getFinishBadgeBonuses.allQuests — assignment (line 30)
- getFinishBadgeBonuses.finishQuest — assignment (line 31)
- getProgressionIconVO — function (line 44)
  - Arguments: cycleNumber; playerLevel; epicController
  - Defaults: Name(id='None', ctx=Load())
  - Decorators: Call(func=Attribute(value=Name(id='dependency', ctx=Load()), attr='replace_none_kwargs', ctx=Load()), args=[], keywords=[keyword(arg='epicController', value=Name(id='IEpicBattleMetaGameController', ctx=Load()))], starargs=None, kwargs=None)
- getProgressionIconVO.playerLevelStr — assignment (line 46)
- getProgressionIconVO.season — assignment (line 47)
- getProgressionIconVODict — function (line 51)
  - Arguments: cycleNumber; playerLevel
- _getProgressionIconBackgroundId — function (line 55)
  - Arguments: level

## Imports and inheritance

- after_battle_reward_view_helpers -> __future__ (IMPORTS, line 2)
- after_battle_reward_view_helpers -> logging (IMPORTS, line 3)
- after_battle_reward_view_helpers -> collections (IMPORTS, line 4)
- after_battle_reward_view_helpers -> itertools (IMPORTS, line 5)
- after_battle_reward_view_helpers -> helpers (IMPORTS, line 6)
- after_battle_reward_view_helpers -> skeletons.gui.game_control (IMPORTS, line 7)
- after_battle_reward_view_helpers -> skeletons.gui.server_events (IMPORTS, line 8)
- after_battle_reward_view_helpers -> skeletons.gui.shared (IMPORTS, line 9)
- after_battle_reward_view_helpers -> epic_constants (IMPORTS, line 10)

## Function and method calls

- after_battle_reward_view_helpers -> logging.getLogger (line 11)
- after_battle_reward_view_helpers -> namedtuple (line 12)
- getQuestBonuses -> eventsCache.getAllQuests (line 16)
- getQuestBonuses -> allQuests.get (line 17)
- getQuestBonuses -> bonuses.extend (line 23)
- getQuestBonuses -> allQuests.get().getBonuses (line 23)
- getQuestBonuses -> allQuests.get (line 23)
- getFinishBadgeBonuses -> eventsCache.getAllQuests (line 30)
- getFinishBadgeBonuses -> allQuests.get (line 31)
- getFinishBadgeBonuses -> finishQuest.getBonuses (line 35)
- getFinishBadgeBonuses -> all (line 36)
- getFinishBadgeBonuses -> chain.from_iterable (line 36)
- getFinishBadgeBonuses -> d.getBadges (line 36)
- getFinishBadgeBonuses -> finishQuest.getBonuses (line 36)
- getFinishBadgeBonuses -> finishQuest.getBonuses (line 37)
- getFinishBadgeBonuses -> all (line 38)
- getFinishBadgeBonuses -> t.getNeededCount (line 38)
- getFinishBadgeBonuses -> itemsCache.items.tokens.getTokenCount (line 38)
- getFinishBadgeBonuses -> t.getID (line 38)
- getFinishBadgeBonuses -> finishQuest.accountReqs.getTokens (line 38)
- getFinishBadgeBonuses -> finishQuest.getBonuses (line 39)
- getProgressionIconVO -> str (line 46)
- getProgressionIconVO -> epicController.getCurrentSeason (line 47)
- getProgressionIconVO -> epicController.getNextSeason (line 47)
- getProgressionIconVO -> ProgressionLevelIconVO (line 48)
- getProgressionIconVO -> season.isSingleCycleSeason (line 48)
- getProgressionIconVO -> int2roman (line 48)
- getProgressionIconVO -> _getProgressionIconBackgroundId (line 48)
- getProgressionIconVODict -> getProgressionIconVO()._asdict (line 52)
- getProgressionIconVODict -> getProgressionIconVO (line 52)
- _getProgressionIconBackgroundId -> enumerate (line 59)

## Attribute access

- logging.getLogger [LOAD] (line 11)
- eventsCache.getAllQuests [LOAD] (line 16)
- allQuests.get [LOAD] (line 17)
- bonuses.extend [LOAD] (line 23)
- allQuests.get().getBonuses [LOAD] (line 23)
- allQuests.get [LOAD] (line 23)
- eventsCache.getAllQuests [LOAD] (line 30)
- allQuests.get [LOAD] (line 31)
- finishQuest.getBonuses [LOAD] (line 35)
- b.isAchieved [LOAD] (line 36)
- chain.from_iterable [LOAD] (line 36)
- d.getBadges [LOAD] (line 36)
- finishQuest.getBonuses [LOAD] (line 36)
- finishQuest.getBonuses [LOAD] (line 37)
- t.getNeededCount [LOAD] (line 38)
- itemsCache.items.tokens.getTokenCount [LOAD] (line 38)
- itemsCache.items.tokens [LOAD] (line 38)
- itemsCache.items [LOAD] (line 38)
- t.getID [LOAD] (line 38)
- finishQuest.accountReqs.getTokens [LOAD] (line 38)
- finishQuest.accountReqs [LOAD] (line 38)
- finishQuest.getBonuses [LOAD] (line 39)
- epicController.getCurrentSeason [LOAD] (line 47)
- epicController.getNextSeason [LOAD] (line 47)
- season.isSingleCycleSeason [LOAD] (line 48)
- getProgressionIconVO()._asdict [LOAD] (line 52)

## Control flow and exception handling

- IF in getQuestBonuses (line 19)
- FOR in getQuestBonuses (line 20)
- FOR in getQuestBonuses (line 21)
- IF in getQuestBonuses (line 22)
- RETURN in getQuestBonuses (line 25)
- IF in getFinishBadgeBonuses (line 32)
- RETURN in getFinishBadgeBonuses (line 33)
- IF in getFinishBadgeBonuses (line 34)
- RETURN in getFinishBadgeBonuses (line 35)
- IF in getFinishBadgeBonuses (line 36)
- RETURN in getFinishBadgeBonuses (line 37)
- IF in getFinishBadgeBonuses (line 38)
- RETURN in getFinishBadgeBonuses (line 39)
- RETURN in getFinishBadgeBonuses (line 41)
- RETURN in getProgressionIconVO (line 48)
- RETURN in getProgressionIconVODict (line 52)
- IF in _getProgressionIconBackgroundId (line 56)
- RETURN in _getProgressionIconBackgroundId (line 57)
- FOR in _getProgressionIconBackgroundId (line 59)
- IF in _getProgressionIconBackgroundId (line 60)
- RETURN in _getProgressionIconBackgroundId (line 61)
- RETURN in _getProgressionIconBackgroundId (line 63)

## Name references

- logging in after_battle_reward_view_helpers (line 11)
- __name__ in after_battle_reward_view_helpers (line 11)
- namedtuple in after_battle_reward_view_helpers (line 12)
- eventsCache in getQuestBonuses (line 16)
- allQuests in getQuestBonuses (line 17)
- currentLevelQuestID in getQuestBonuses (line 17)
- None in getQuestBonuses (line 17)
- currentLevelQuest in getQuestBonuses (line 19)
- questsProgressData in getQuestBonuses (line 19)
- questIDs in getQuestBonuses (line 20)
- questsProgressData in getQuestBonuses (line 21)
- questID in getQuestBonuses (line 22)
- q in getQuestBonuses (line 22)
- bonuses in getQuestBonuses (line 23)
- allQuests in getQuestBonuses (line 23)
- q in getQuestBonuses (line 23)
- bonuses in getQuestBonuses (line 25)
- eventsCache in getFinishBadgeBonuses (line 30)
- allQuests in getFinishBadgeBonuses (line 31)
- finishQuestID in getFinishBadgeBonuses (line 31)
- None in getFinishBadgeBonuses (line 31)
- finishQuest in getFinishBadgeBonuses (line 32)
- None in getFinishBadgeBonuses (line 32)
- finishQuestID in getFinishBadgeBonuses (line 34)
- questsProgressData in getFinishBadgeBonuses (line 34)
- finishQuest in getFinishBadgeBonuses (line 35)
- all in getFinishBadgeBonuses (line 36)
- b in getFinishBadgeBonuses (line 36)
- chain in getFinishBadgeBonuses (line 36)
- d in getFinishBadgeBonuses (line 36)
- finishQuest in getFinishBadgeBonuses (line 36)
- finishQuest in getFinishBadgeBonuses (line 37)
- all in getFinishBadgeBonuses (line 38)
- t in getFinishBadgeBonuses (line 38)
- itemsCache in getFinishBadgeBonuses (line 38)
- t in getFinishBadgeBonuses (line 38)
- finishQuest in getFinishBadgeBonuses (line 38)
- finishQuest in getFinishBadgeBonuses (line 39)
- playerLevel in getProgressionIconVO (line 46)
- None in getProgressionIconVO (line 46)
- str in getProgressionIconVO (line 46)
- playerLevel in getProgressionIconVO (line 46)
- None in getProgressionIconVO (line 46)
- epicController in getProgressionIconVO (line 47)
- epicController in getProgressionIconVO (line 47)
- ProgressionLevelIconVO in getProgressionIconVO (line 48)
- season in getProgressionIconVO (line 48)
- season in getProgressionIconVO (line 48)
- int2roman in getProgressionIconVO (line 48)
- cycleNumber in getProgressionIconVO (line 48)
- playerLevelStr in getProgressionIconVO (line 48)
- _getProgressionIconBackgroundId in getProgressionIconVO (line 48)
- playerLevel in getProgressionIconVO (line 48)
- getProgressionIconVO in getProgressionIconVODict (line 52)
- cycleNumber in getProgressionIconVODict (line 52)
- playerLevel in getProgressionIconVODict (line 52)
- level in _getProgressionIconBackgroundId (line 56)
- None in _getProgressionIconBackgroundId (line 56)
- enumerate in _getProgressionIconBackgroundId (line 59)
- EPIC_BATTLE_LEVEL_IMAGE_INDEX in _getProgressionIconBackgroundId (line 59)
- level in _getProgressionIconBackgroundId (line 60)
- levelRange in _getProgressionIconBackgroundId (line 60)
- index in _getProgressionIconBackgroundId (line 61)
