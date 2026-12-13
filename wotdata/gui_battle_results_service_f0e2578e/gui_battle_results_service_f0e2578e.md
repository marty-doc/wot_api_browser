# gui.battle_results.service runtime API

- Module: gui.battle_results.service
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:44:26Z
- Symbols: 451
- Resources: 0

## Runtime symbols

### gui.battle_results.service

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BaseStateObserver", 
    "BattleResultsGetter", 
    "BattleResultsService", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "IAppLoader", 
    "IBattleMattersController", 
    "IBattleResultStatsCtrl", 
    "IBattleResultsService", 
    "IBattleSessionProvider", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "PREMIUM_STATE", 
    "PREMIUM_TYPE", 
    "PlayerAccount", 
    "PlayerSatisfactionRating", 
    "PlayerSatisfactionRatingProcessor", 
    "PostBattleResultsStateMixin", 
    "PremiumBonusApplier", 
    "RegularStatsComposer", 
    "SoftException", 
    "SystemMessages", 
    "WindowLayer", 
    "_PostBattleFakeData", 
    "_PostBattleStatesObserver", 
    "_logger", 
    "adisp_async", 
    "adisp_process", 
    "collectBattleResultStatsCtrl", 
    "context", 
    "createStatsCtrl", 
    "decorators", 
    "dependency", 
    "emblems", 
    "event_dispatcher", 
    "events", 
    "g_eventBus", 
    "g_pbsFakeData", 
    "getLobbyStateMachine", 
    "isDeveloperFunc", 
    "logging", 
    "pushNoBattleResultsDataMessage", 
    "renewableSubscriptionsConfigSchema", 
    "reusable", 
    "stored_sorting", 
    "typing", 
    "vehicles"
  ]
}

### gui.battle_results.service.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.battle_results.service.BaseStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.service.BaseStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BaseStateObserver"
}

### gui.battle_results.service.BaseStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BaseStateObserver"
}

### gui.battle_results.service.BaseStateObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BaseStateObserver"
}

### gui.battle_results.service.BaseStateObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BaseStateObserver"
}

### gui.battle_results.service.BaseStateObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BaseStateObserver"
}

### gui.battle_results.service.BattleResultsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.battle_results.service.BattleResultsGetter._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsGetter"
}

### gui.battle_results.service.BattleResultsGetter._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsGetter"
}

### gui.battle_results.service.BattleResultsGetter._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsGetter"
}

### gui.battle_results.service.BattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "_BattleResultsService__appliedAddXPBonus", 
    "_BattleResultsService__battleResults", 
    "_BattleResultsService__buy", 
    "_BattleResultsService__eventsManager", 
    "_BattleResultsService__getAdditionalXPBattles", 
    "_BattleResultsService__handleLobbyViewLoaded", 
    "_BattleResultsService__makePremiumState", 
    "_BattleResultsService__notifyBattleResultsPosted", 
    "_BattleResultsService__onAddXPBonusChanged", 
    "_BattleResultsService__onPremiumBought", 
    "_BattleResultsService__onViewLoaded", 
    "_BattleResultsService__playerSatisfactionRatings", 
    "_BattleResultsService__postStatistics", 
    "_BattleResultsService__showResults", 
    "_BattleResultsService__statsCtrls", 
    "_BattleResultsService__updateReusableInfo", 
    "_BattleResultsService__updateStatsCtrl", 
    "appLoader", 
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "battleMatters", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "itemsCache", 
    "lobbyContext", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "resetPlayerSatisfactionRatings", 
    "saveStatsSorting", 
    "sessionProvider", 
    "submitPlayerSatisfactionRating", 
    "waitForBattleResults", 
    "wotPlusController"
  ], 
  "bases": [
    "skeletons.gui.battle_results.IBattleResultsService"
  ]
}

### gui.battle_results.service.BattleResultsService._BattleResultsService__getAdditionalXPBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService._BattleResultsService__handleLobbyViewLoaded

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService._BattleResultsService__makePremiumState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService._BattleResultsService__notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService._BattleResultsService__onAddXPBonusChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService._BattleResultsService__onPremiumBought

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService._BattleResultsService__onViewLoaded

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService._BattleResultsService__postStatistics

- Kind: method
- Signature: (self, reusableInfo, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService._BattleResultsService__showResults

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService._BattleResultsService__updateReusableInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService._BattleResultsService__updateStatsCtrl

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.requestEmblem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.requestResults

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.resetPlayerSatisfactionRatings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.BattleResultsService.waitForBattleResults

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

### gui.battle_results.service.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.service.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.service.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IAppLoader"
}

### gui.battle_results.service.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IAppLoader"
}

### gui.battle_results.service.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IAppLoader"
}

### gui.battle_results.service.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IAppLoader"
}

### gui.battle_results.service.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IAppLoader"
}

### gui.battle_results.service.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IAppLoader"
}

### gui.battle_results.service.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IAppLoader"
}

### gui.battle_results.service.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IAppLoader"
}

### gui.battle_results.service.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IAppLoader"
}

### gui.battle_results.service.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IAppLoader"
}

### gui.battle_results.service.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IAppLoader"
}

### gui.battle_results.service.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IAppLoader"
}

### gui.battle_results.service.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IAppLoader"
}

### gui.battle_results.service.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IAppLoader"
}

### gui.battle_results.service.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IAppLoader"
}

### gui.battle_results.service.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IAppLoader"
}

### gui.battle_results.service.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IAppLoader"
}

### gui.battle_results.service.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IAppLoader"
}

### gui.battle_results.service.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IAppLoader"
}

### gui.battle_results.service.IBattleMattersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.service.IBattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

### gui.battle_results.service.IBattleResultStatsCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CTRL_IMPL_TYPE_FLASH", 
    "CTRL_IMPL_TYPE_GAMEFACE", 
    "clear", 
    "ctrlImplType", 
    "getResults", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "representativeArenaBonusType", 
    "setResults"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.service.IBattleResultStatsCtrl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultStatsCtrl"
}

### gui.battle_results.service.IBattleResultStatsCtrl.ctrlImplType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IBattleResultStatsCtrl"
}

### gui.battle_results.service.IBattleResultStatsCtrl.getResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultStatsCtrl"
}

### gui.battle_results.service.IBattleResultStatsCtrl.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultStatsCtrl"
}

### gui.battle_results.service.IBattleResultStatsCtrl.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultStatsCtrl"
}

### gui.battle_results.service.IBattleResultStatsCtrl.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultStatsCtrl"
}

### gui.battle_results.service.IBattleResultStatsCtrl.representativeArenaBonusType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultStatsCtrl"
}

### gui.battle_results.service.IBattleResultStatsCtrl.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultStatsCtrl"
}

### gui.battle_results.service.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.service.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

### gui.battle_results.service.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

### gui.battle_results.service.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

### gui.battle_results.service.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

### gui.battle_results.service.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

### gui.battle_results.service.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

### gui.battle_results.service.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

### gui.battle_results.service.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

### gui.battle_results.service.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

### gui.battle_results.service.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

### gui.battle_results.service.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

### gui.battle_results.service.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

### gui.battle_results.service.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

### gui.battle_results.service.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

### gui.battle_results.service.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

### gui.battle_results.service.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

### gui.battle_results.service.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

### gui.battle_results.service.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

### gui.battle_results.service.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

### gui.battle_results.service.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

### gui.battle_results.service.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.service.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.battle_results.service.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IItemsCache"
}

### gui.battle_results.service.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IItemsCache"
}

### gui.battle_results.service.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IItemsCache"
}

### gui.battle_results.service.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IItemsCache"
}

### gui.battle_results.service.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IItemsCache"
}

### gui.battle_results.service.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IItemsCache"
}

### gui.battle_results.service.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IItemsCache"
}

### gui.battle_results.service.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.service.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.ILobbyContext"
}

### gui.battle_results.service.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.battle_results.service.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

### gui.battle_results.service.PREMIUM_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BOUGHT", 
    "BUY_ENABLED", 
    "HAS_ALREADY", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.service.PREMIUM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

### gui.battle_results.service.PREMIUM_TYPE.activePremium

- Kind: method
- Signature: (cls, premMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PREMIUM_TYPE"
}

### gui.battle_results.service.PREMIUM_TYPE.initialData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PREMIUM_TYPE"
}

### gui.battle_results.service.PlayerAccount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 173, 
  "attribute_names": [
    "_PlayerAccount__cancelCommands", 
    "_PlayerAccount__doCmd", 
    "_PlayerAccount__getRequestID", 
    "_PlayerAccount__onStreamCompletePredef", 
    "_doCmdInt", 
    "_doCmdInt2", 
    "_doCmdInt2Str", 
    "_doCmdInt3", 
    "_doCmdInt3Str", 
    "_doCmdInt4", 
    "_doCmdIntArr", 
    "_doCmdIntArrStrArr", 
    "_doCmdIntStr", 
    "_doCmdIntStrArr", 
    "_doCmdNoArgs", 
    "_doCmdStr", 
    "_doCmdStrArr", 
    "_initTimeCorrection", 
    "_prbEntity", 
    "_subscribeForStream", 
    "_synchronizeCacheDict", 
    "_synchronizeCacheSimpleValue", 
    "_synchronizeDisabledPersonalMissions", 
    "_synchronizeEventNotifications", 
    "_synchronizeServerSettings", 
    "_update", 
    "activateClanBooster", 
    "activateGoodie", 
    "activatePersonalMissionsSeason", 
    "addBlueprintFragment", 
    "addCrewBooks", 
    "addEquipment", 
    "banUnbanUser", 
    "changeEventEnqueueData", 
    "connectionMgr", 
    "createArenaFromQueue", 
    "deactivateClanBoosters", 
    "dequeueEventBattles", 
    "dequeueMapbox", 
    "dequeueMapsTraininig", 
    "dequeueRandom", 
    "dequeueRanked", 
    "dequeueWinback", 
    "dismountEnhancement", 
    "doActions", 
    "enqueueEventBattles", 
    "enqueueMapbox", 
    "enqueueMapsTraininig", 
    "enqueueRandom", 
    "enqueueRanked", 
    "enqueueWinback", 
    "exchangeBlueprintsSale", 
    "flushArenaRelations", 
    "getPersonalMissionReward", 
    "getPersonalMissionsQuestRewards", 
    "getServerSettings", 
    "getUnpackedEventsData", 
    "handleKeyEvent", 
    "hangarSpace", 
    "isInBattleQueue", 
    "lobbyContext", 
    "logUXEvents", 
    "logXMPPEvents", 
    "makeDenunciation", 
    "messenger_onActionByServer_chat2", 
    "objectsSelectionEnabled", 
    "onArenaCreated", 
    "onArenaJoinFailure", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onCenterIsLongDisconnected", 
    "onClanInfoReceived", 
    "onCmdResponse", 
    "onCmdResponseExt", 
    "onDequeued", 
    "onEnqueueFailure", 
    "onEnqueued", 
    "onGlobalMapReply", 
    "onGlobalMapUpdate", 
    "onIGRTypeChanged", 
    "onKickedFromArena", 
    "onKickedFromPrebattle", 
    "onKickedFromQueue", 
    "onKickedFromServer", 
    "onPrebattleJoinFailure", 
    "onPrebattleJoined", 
    "onPrebattleLeft", 
    "onSendPrebattleInvites", 
    "onStreamComplete", 
    "onTokenReceived", 
    "onUnitBrowserError", 
    "onUnitBrowserResultsSet", 
    "onUnitBrowserResultsUpdate", 
    "onUnitCallOk", 
    "onUnitError", 
    "onUnitNotify", 
    "onUnitUpdate", 
    "pausePersonalMissions", 
    "pawnFreeAwardList", 
    "prb_acceptInvite", 
    "prb_assign", 
    "prb_assignGroup", 
    "prb_changeArena", 
    "prb_changeArenaVoip", 
    "prb_changeComment", 
    "prb_changeGameplaysMask", 
    "prb_changeOpenStatus", 
    "prb_changeRoundLength", 
    "prb_createDev", 
    "prb_createTraining", 
    "prb_declineInvite", 
    "prb_join", 
    "prb_kick", 
    "prb_leave", 
    "prb_notReady", 
    "prb_ready", 
    "prb_sendInvites", 
    "prb_swapGroupsWithinTeam", 
    "prb_swapTeams", 
    "prb_swapTeamsWithinGroup", 
    "prb_teamNotReady", 
    "prb_teamReady", 
    "processInvitations", 
    "receiveActiveArenas", 
    "receiveConversionResults", 
    "receiveMultipleOfferGifts", 
    "receiveNotification", 
    "receiveOfferGift", 
    "receivePrebattleRoster", 
    "receivePrebattles", 
    "receiveQueueInfo", 
    "receiveServerStats", 
    "registerWithPlayerSatisfactionMgr", 
    "reloadShop", 
    "removeEquipment", 
    "removeGoodie", 
    "requestAccountDossier", 
    "requestMapsTrainingInitialConfiguration", 
    "requestPlayerClanInfo", 
    "requestPlayerGlobalRating", 
    "requestPlayerInfo", 
    "requestPlayersGlobalRating", 
    "requestPrebattleRoster", 
    "requestPrebattles", 
    "requestPrebattlesByName", 
    "requestQueueInfo", 
    "requestServerStats", 
    "requestSingleToken", 
    "requestToken", 
    "requestVehicleDossier", 
    "requestWGMBalanceInfo", 
    "resetPersonalMissions", 
    "resyncDossiers", 
    "runQuest", 
    "selectPersonalMissions", 
    "sendNotificationReply", 
    "setEnhancement", 
    "setLanguage", 
    "setOfferBannerSeen", 
    "setServiceRecordCustomizations", 
    "showGUI", 
    "startWatchingReplay", 
    "submitPlayerSatisfactionRating", 
    "targetBlur", 
    "targetFocus", 
    "unlockPostProgressionTree", 
    "update", 
    "updatePrebattle", 
    "verifyFinPassword"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "ClientChat.ClientChat"
  ]
}

### gui.battle_results.service.PlayerAccount._PlayerAccount__cancelCommands

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._PlayerAccount__doCmd

- Kind: method
- Signature: (self, doCmdMethod, cmd, callback, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._PlayerAccount__getRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._doCmdInt

- Kind: method
- Signature: (self, cmd, int_, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._doCmdInt2

- Kind: method
- Signature: (self, cmd, int1, int2, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._doCmdInt2Str

- Kind: method
- Signature: (self, cmd, int1, int2, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._doCmdInt3

- Kind: method
- Signature: (self, cmd, int1, int2, int3, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._doCmdInt3Str

- Kind: method
- Signature: (self, cmd, int1, int2, int3, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._doCmdInt4

- Kind: method
- Signature: (self, cmd, int1, int2, int3, int4, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._doCmdIntArr

- Kind: method
- Signature: (self, cmd, arr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._doCmdIntArrStrArr

- Kind: method
- Signature: (self, cmd, intArr, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._doCmdIntStr

- Kind: method
- Signature: (self, cmd, int1, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._doCmdIntStrArr

- Kind: method
- Signature: (self, cmd, int1, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._doCmdNoArgs

- Kind: method
- Signature: (self, cmd, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._doCmdStr

- Kind: method
- Signature: (self, cmd, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._doCmdStrArr

- Kind: method
- Signature: (self, cmd, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._initTimeCorrection

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._subscribeForStream

- Kind: method
- Signature: (self, requestID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._synchronizeCacheDict

- Kind: method
- Signature: (self, repDict, diffDict, key, syncMode, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._synchronizeCacheSimpleValue

- Kind: method
- Signature: (self, accountPropName, diffDict, key, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._synchronizeDisabledPersonalMissions

- Kind: method
- Signature: (self, diffDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._synchronizeEventNotifications

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._synchronizeServerSettings

- Kind: method
- Signature: (self, diffDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount._update

- Kind: method
- Signature: (self, triggerEvents, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.activateClanBooster

- Kind: method
- Signature: (self, boosterId, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.activateGoodie

- Kind: method
- Signature: (self, goodieID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.activatePersonalMissionsSeason

- Kind: method
- Signature: (self, branches, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.addBlueprintFragment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.addCrewBooks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.addEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.banUnbanUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.changeEventEnqueueData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.createArenaFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.deactivateClanBoosters

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.dequeueEventBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.dequeueMapbox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.dequeueMapsTraininig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.dequeueRandom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.dequeueRanked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.dequeueWinback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.dismountEnhancement

- Kind: method
- Signature: (self, vehicleInvID, slot, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.doActions

- Kind: method
- Signature: (self, doActionsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.enqueueEventBattles

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.enqueueMapbox

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.enqueueMapsTraininig

- Kind: method
- Signature: (self, mapGeometryID, vehCompDescr, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.enqueueRandom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.enqueueRanked

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.enqueueWinback

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.exchangeBlueprintsSale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.flushArenaRelations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.getPersonalMissionReward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.getPersonalMissionsQuestRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.getUnpackedEventsData

- Kind: method
- Signature: (self, typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.isInBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.logUXEvents

- Kind: method
- Signature: (self, intArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.logXMPPEvents

- Kind: method
- Signature: (self, intArr, strArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.makeDenunciation

- Kind: method
- Signature: (self, violatorID, topicID, violatorKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.messenger_onActionByServer_chat2

- Kind: method
- Signature: (self, actionID, reqID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.objectsSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onArenaCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onArenaJoinFailure

- Kind: method
- Signature: (self, errorCode, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onCenterIsLongDisconnected

- Kind: method
- Signature: (self, isLongDisconnected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onClanInfoReceived

- Kind: method
- Signature: (self, clanDBID, clanName, clanAbbrev, clanMotto, clanDescription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onCmdResponse

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onCmdResponseExt

- Kind: method
- Signature: (self, requestID, resultID, errorStr, ext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onDequeued

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onEnqueueFailure

- Kind: method
- Signature: (self, queueType, errorCode, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onEnqueued

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onGlobalMapReply

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onGlobalMapUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onIGRTypeChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onKickedFromArena

- Kind: method
- Signature: (self, reasonCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onKickedFromPrebattle

- Kind: method
- Signature: (self, reasonCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onKickedFromQueue

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onPrebattleJoinFailure

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onPrebattleJoined

- Kind: method
- Signature: (self, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onPrebattleLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onSendPrebattleInvites

- Kind: method
- Signature: (self, dbID, name, clanDBID, clanAbbrev, prebattleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onStreamComplete

- Kind: method
- Signature: (self, streamID, desc, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onTokenReceived

- Kind: method
- Signature: (self, requestID, tokenType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onUnitBrowserError

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onUnitBrowserResultsSet

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onUnitBrowserResultsUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onUnitCallOk

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onUnitError

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onUnitNotify

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.onUnitUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.pausePersonalMissions

- Kind: method
- Signature: (self, personalMissionsIDs, questType, enable, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.pawnFreeAwardList

- Kind: method
- Signature: (self, questType, questID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_acceptInvite

- Kind: method
- Signature: (self, prebattleID, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_assign

- Kind: method
- Signature: (self, playerID, roster, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_assignGroup

- Kind: method
- Signature: (self, playerID, roster, group, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_changeArena

- Kind: method
- Signature: (self, arenaTypeID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_changeArenaVoip

- Kind: method
- Signature: (self, arenaVoipChannels, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_changeComment

- Kind: method
- Signature: (self, comment, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_changeGameplaysMask

- Kind: method
- Signature: (self, gameplaysMask, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_changeOpenStatus

- Kind: method
- Signature: (self, isOpened, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_changeRoundLength

- Kind: method
- Signature: (self, roundLength, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_createDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_createTraining

- Kind: method
- Signature: (self, arenaTypeID, roundLength, isOpened, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_declineInvite

- Kind: method
- Signature: (self, prebattleID, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_join

- Kind: method
- Signature: (self, prebattleID, clusterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_kick

- Kind: method
- Signature: (self, playerID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_leave

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_notReady

- Kind: method
- Signature: (self, state, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_ready

- Kind: method
- Signature: (self, vehInvID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_sendInvites

- Kind: method
- Signature: (self, accountsToInvite, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_swapGroupsWithinTeam

- Kind: method
- Signature: (self, team, groupA, groupB, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_swapTeams

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_swapTeamsWithinGroup

- Kind: method
- Signature: (self, group, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_teamNotReady

- Kind: method
- Signature: (self, team, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.prb_teamReady

- Kind: method
- Signature: (self, team, force, gameplaysMask, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.processInvitations

- Kind: method
- Signature: (self, invitations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.receiveActiveArenas

- Kind: method
- Signature: (self, arenas)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.receiveConversionResults

- Kind: method
- Signature: (self, resultsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.receiveMultipleOfferGifts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.receiveNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.receiveOfferGift

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.receivePrebattleRoster

- Kind: method
- Signature: (self, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.receivePrebattles

- Kind: method
- Signature: (self, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.receiveQueueInfo

- Kind: method
- Signature: (self, queueInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.receiveServerStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.registerWithPlayerSatisfactionMgr

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.reloadShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.removeEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.removeGoodie

- Kind: method
- Signature: (self, goodieID, count, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.requestAccountDossier

- Kind: method
- Signature: (self, accountID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.requestMapsTrainingInitialConfiguration

- Kind: method
- Signature: (self, accountID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.requestPlayerClanInfo

- Kind: method
- Signature: (self, databaseID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.requestPlayerGlobalRating

- Kind: method
- Signature: (self, accountID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.requestPlayerInfo

- Kind: method
- Signature: (self, databaseID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.requestPlayersGlobalRating

- Kind: method
- Signature: (self, accountIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.requestPrebattleRoster

- Kind: method
- Signature: (self, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.requestPrebattles

- Kind: method
- Signature: (self, prbType, sort_key, idle, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.requestPrebattlesByName

- Kind: method
- Signature: (self, prbType, idle, creatorMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.requestQueueInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.requestServerStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.requestSingleToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.requestToken

- Kind: method
- Signature: (self, requestID, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.requestVehicleDossier

- Kind: method
- Signature: (self, databaseID, vehTypeCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.requestWGMBalanceInfo

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.resetPersonalMissions

- Kind: method
- Signature: (self, personalMissionsIDs, questType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.resyncDossiers

- Kind: method
- Signature: (self, isFullResync)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.runQuest

- Kind: method
- Signature: (self, questType, questIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.selectPersonalMissions

- Kind: method
- Signature: (self, personalMissionsIDs, questType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.sendNotificationReply

- Kind: method
- Signature: (self, notificationID, purge, actionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.setEnhancement

- Kind: method
- Signature: (self, vehicleInvID, slot, enhancementID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.setLanguage

- Kind: method
- Signature: (self, language)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.setOfferBannerSeen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.setServiceRecordCustomizations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.showGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.startWatchingReplay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.submitPlayerSatisfactionRating

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.targetBlur

- Kind: method
- Signature: (self, prevEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.targetFocus

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.unlockPostProgressionTree

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.updatePrebattle

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerAccount.verifyFinPassword

- Kind: method
- Signature: (self, finPassword, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

### gui.battle_results.service.PlayerSatisfactionRating

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BETTER", 
    "NONE", 
    "USUAL", 
    "WORSE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.battle_results.service.PlayerSatisfactionRatingProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.battle_results.service.PlayerSatisfactionRatingProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PlayerSatisfactionRatingProcessor"
}

### gui.battle_results.service.PostBattleResultsStateMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.service.PremiumBonusApplier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_getMessagePrefix", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.battle_results.service.PremiumBonusApplier._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PremiumBonusApplier"
}

### gui.battle_results.service.PremiumBonusApplier._getMessagePrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PremiumBonusApplier"
}

### gui.battle_results.service.PremiumBonusApplier._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.PremiumBonusApplier"
}

### gui.battle_results.service.RegularStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onResultsPosted"
  ], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

### gui.battle_results.service.RegularStatsComposer.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service.RegularStatsComposer"
}

### gui.battle_results.service.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.battle_results.service.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_results.service._PostBattleFakeData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_PostBattleFakeData__itemsCache", 
    "getVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.service._PostBattleFakeData.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service._PostBattleFakeData"
}

### gui.battle_results.service._PostBattleStatesObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.battle_results.service._PostBattleStatesObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service._PostBattleStatesObserver"
}

### gui.battle_results.service._PostBattleStatesObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.service._PostBattleStatesObserver"
}

### gui.battle_results.service._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.battle_results.service.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.service.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.service.collectBattleResultStatsCtrl

- Kind: function
- Signature: (bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.service.createStatsCtrl

- Kind: function
- Signature: (reusableInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.service.g_pbsFakeData

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "vehCameraSmallOffset", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehCameraMediumOffset", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleName", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "vehicleAndOffsets", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "gui.battle_results.service._PostBattleFakeData"
}

### gui.battle_results.service.getLobbyStateMachine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.service.isDeveloperFunc

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.service.pushNoBattleResultsDataMessage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.service.renewableSubscriptionsConfigSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_results.service.BaseStateObserver — DECLARES_METHOD → gui.battle_results.service.BaseStateObserver.clear (Runtime class dictionary)
- gui.battle_results.service.BaseStateObserver — DECLARES_METHOD → gui.battle_results.service.BaseStateObserver.isObservingState (Runtime class dictionary)
- gui.battle_results.service.BaseStateObserver — DECLARES_METHOD → gui.battle_results.service.BaseStateObserver.onEnterState (Runtime class dictionary)
- gui.battle_results.service.BaseStateObserver — DECLARES_METHOD → gui.battle_results.service.BaseStateObserver.onExitState (Runtime class dictionary)
- gui.battle_results.service.BaseStateObserver — DECLARES_METHOD → gui.battle_results.service.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gui.battle_results.service.BaseStateObserver — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.service.BattleResultsGetter — DECLARES_METHOD → gui.battle_results.service.BattleResultsGetter._errorHandler (Runtime class dictionary)
- gui.battle_results.service.BattleResultsGetter — DECLARES_METHOD → gui.battle_results.service.BattleResultsGetter._request (Runtime class dictionary)
- gui.battle_results.service.BattleResultsGetter — DECLARES_METHOD → gui.battle_results.service.BattleResultsGetter._successHandler (Runtime class dictionary)
- gui.battle_results.service.BattleResultsGetter — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService._BattleResultsService__getAdditionalXPBattles (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService._BattleResultsService__handleLobbyViewLoaded (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService._BattleResultsService__makePremiumState (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService._BattleResultsService__notifyBattleResultsPosted (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService._BattleResultsService__onAddXPBonusChanged (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService._BattleResultsService__onPremiumBought (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService._BattleResultsService__onViewLoaded (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService._BattleResultsService__postStatistics (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService._BattleResultsService__showResults (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService._BattleResultsService__updateReusableInfo (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService._BattleResultsService__updateStatsCtrl (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.clear (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.fini (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.getResultsVO (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.init (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.postResult (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.requestEmblem (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.requestResults (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.resetPlayerSatisfactionRatings (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — DECLARES_METHOD → gui.battle_results.service.BattleResultsService.waitForBattleResults (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService — INHERITS → skeletons.gui.battle_results.IBattleResultsService (Runtime class __bases__)
- gui.battle_results.service.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.service.IAppLoader — DECLARES_METHOD → gui.battle_results.service.IAppLoader.attachCursor (Runtime class dictionary)
- gui.battle_results.service.IAppLoader — DECLARES_METHOD → gui.battle_results.service.IAppLoader.changeSpace (Runtime class dictionary)
- gui.battle_results.service.IAppLoader — DECLARES_METHOD → gui.battle_results.service.IAppLoader.createBattle (Runtime class dictionary)
- gui.battle_results.service.IAppLoader — DECLARES_METHOD → gui.battle_results.service.IAppLoader.createLobby (Runtime class dictionary)
- gui.battle_results.service.IAppLoader — DECLARES_METHOD → gui.battle_results.service.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.battle_results.service.IAppLoader — DECLARES_METHOD → gui.battle_results.service.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.battle_results.service.IAppLoader — DECLARES_METHOD → gui.battle_results.service.IAppLoader.detachCursor (Runtime class dictionary)
- gui.battle_results.service.IAppLoader — DECLARES_METHOD → gui.battle_results.service.IAppLoader.fini (Runtime class dictionary)
- gui.battle_results.service.IAppLoader — DECLARES_METHOD → gui.battle_results.service.IAppLoader.getApp (Runtime class dictionary)
- gui.battle_results.service.IAppLoader — DECLARES_METHOD → gui.battle_results.service.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.battle_results.service.IAppLoader — DECLARES_METHOD → gui.battle_results.service.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.battle_results.service.IAppLoader — DECLARES_METHOD → gui.battle_results.service.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.battle_results.service.IAppLoader — DECLARES_METHOD → gui.battle_results.service.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.battle_results.service.IAppLoader — DECLARES_METHOD → gui.battle_results.service.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.battle_results.service.IAppLoader — DECLARES_METHOD → gui.battle_results.service.IAppLoader.handleKey (Runtime class dictionary)
- gui.battle_results.service.IAppLoader — DECLARES_METHOD → gui.battle_results.service.IAppLoader.init (Runtime class dictionary)
- gui.battle_results.service.IAppLoader — DECLARES_METHOD → gui.battle_results.service.IAppLoader.showLobby (Runtime class dictionary)
- gui.battle_results.service.IAppLoader — DECLARES_METHOD → gui.battle_results.service.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.battle_results.service.IAppLoader — DECLARES_METHOD → gui.battle_results.service.IAppLoader.syncCursor (Runtime class dictionary)
- gui.battle_results.service.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.fini (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.init (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.isActive (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_METHOD → gui.battle_results.service.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController — DECLARES_PROPERTY → gui.battle_results.service.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.battle_results.service.IBattleMattersController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.service.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.service.IBattleResultStatsCtrl.clear (Runtime class dictionary)
- gui.battle_results.service.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.service.IBattleResultStatsCtrl.getResults (Runtime class dictionary)
- gui.battle_results.service.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.service.IBattleResultStatsCtrl.getVO (Runtime class dictionary)
- gui.battle_results.service.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.service.IBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- gui.battle_results.service.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.service.IBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- gui.battle_results.service.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.service.IBattleResultStatsCtrl.representativeArenaBonusType (Runtime class dictionary)
- gui.battle_results.service.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.service.IBattleResultStatsCtrl.setResults (Runtime class dictionary)
- gui.battle_results.service.IBattleResultStatsCtrl — DECLARES_PROPERTY → gui.battle_results.service.IBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- gui.battle_results.service.IBattleResultStatsCtrl — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.service.IBattleResultsService — DECLARES_METHOD → gui.battle_results.service.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService — DECLARES_METHOD → gui.battle_results.service.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService — DECLARES_METHOD → gui.battle_results.service.IBattleResultsService.clear (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService — DECLARES_METHOD → gui.battle_results.service.IBattleResultsService.fini (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService — DECLARES_METHOD → gui.battle_results.service.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService — DECLARES_METHOD → gui.battle_results.service.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService — DECLARES_METHOD → gui.battle_results.service.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService — DECLARES_METHOD → gui.battle_results.service.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService — DECLARES_METHOD → gui.battle_results.service.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService — DECLARES_METHOD → gui.battle_results.service.IBattleResultsService.init (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService — DECLARES_METHOD → gui.battle_results.service.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService — DECLARES_METHOD → gui.battle_results.service.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService — DECLARES_METHOD → gui.battle_results.service.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService — DECLARES_METHOD → gui.battle_results.service.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService — DECLARES_METHOD → gui.battle_results.service.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService — DECLARES_METHOD → gui.battle_results.service.IBattleResultsService.postResult (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService — DECLARES_METHOD → gui.battle_results.service.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService — DECLARES_METHOD → gui.battle_results.service.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService — DECLARES_METHOD → gui.battle_results.service.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService — DECLARES_METHOD → gui.battle_results.service.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.service.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_results.service.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_results.service.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_results.service.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_results.service.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_results.service.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_results.service.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_results.service.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_results.service.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.service.IItemsCache — DECLARES_METHOD → gui.battle_results.service.IItemsCache.fini (Runtime class dictionary)
- gui.battle_results.service.IItemsCache — DECLARES_METHOD → gui.battle_results.service.IItemsCache.init (Runtime class dictionary)
- gui.battle_results.service.IItemsCache — DECLARES_METHOD → gui.battle_results.service.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_results.service.IItemsCache — DECLARES_METHOD → gui.battle_results.service.IItemsCache.update (Runtime class dictionary)
- gui.battle_results.service.IItemsCache — DECLARES_PROPERTY → gui.battle_results.service.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_results.service.IItemsCache — DECLARES_PROPERTY → gui.battle_results.service.IItemsCache.items (Runtime property descriptor)
- gui.battle_results.service.IItemsCache — DECLARES_PROPERTY → gui.battle_results.service.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.service.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.update (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_METHOD → gui.battle_results.service.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext — DECLARES_PROPERTY → gui.battle_results.service.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_results.service.ILobbyContext — DECLARES_PROPERTY → gui.battle_results.service.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_results.service.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.getState (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.getTier (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — DECLARES_METHOD → gui.battle_results.service.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.service.PREMIUM_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.service.PREMIUM_TYPE — DECLARES_METHOD → gui.battle_results.service.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.battle_results.service.PREMIUM_TYPE — DECLARES_METHOD → gui.battle_results.service.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._PlayerAccount__cancelCommands (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._PlayerAccount__doCmd (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._PlayerAccount__getRequestID (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._doCmdInt (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._doCmdInt2 (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._doCmdInt2Str (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._doCmdInt3 (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._doCmdInt3Str (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._doCmdInt4 (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._doCmdIntArr (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._doCmdIntArrStrArr (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._doCmdIntStr (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._doCmdIntStrArr (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._doCmdNoArgs (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._doCmdStr (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._doCmdStrArr (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._initTimeCorrection (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._subscribeForStream (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._synchronizeCacheDict (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._synchronizeCacheSimpleValue (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._synchronizeDisabledPersonalMissions (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._synchronizeEventNotifications (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._synchronizeServerSettings (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount._update (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.activateClanBooster (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.activateGoodie (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.activatePersonalMissionsSeason (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.addBlueprintFragment (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.addCrewBooks (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.addEquipment (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.banUnbanUser (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.changeEventEnqueueData (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.createArenaFromQueue (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.deactivateClanBoosters (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.dequeueEventBattles (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.dequeueMapbox (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.dequeueMapsTraininig (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.dequeueRandom (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.dequeueRanked (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.dequeueWinback (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.dismountEnhancement (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.doActions (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.enqueueEventBattles (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.enqueueMapbox (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.enqueueMapsTraininig (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.enqueueRandom (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.enqueueRanked (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.enqueueWinback (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.exchangeBlueprintsSale (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.flushArenaRelations (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.getPersonalMissionReward (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.getPersonalMissionsQuestRewards (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.getServerSettings (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.getUnpackedEventsData (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.handleKeyEvent (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.isInBattleQueue (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.logUXEvents (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.logXMPPEvents (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.makeDenunciation (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.messenger_onActionByServer_chat2 (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.objectsSelectionEnabled (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onArenaCreated (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onArenaJoinFailure (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onBecomeNonPlayer (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onBecomePlayer (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onCenterIsLongDisconnected (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onClanInfoReceived (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onCmdResponse (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onCmdResponseExt (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onDequeued (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onEnqueueFailure (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onEnqueued (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onGlobalMapReply (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onGlobalMapUpdate (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onIGRTypeChanged (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onKickedFromArena (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onKickedFromPrebattle (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onKickedFromQueue (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onKickedFromServer (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onPrebattleJoinFailure (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onPrebattleJoined (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onPrebattleLeft (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onSendPrebattleInvites (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onStreamComplete (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onTokenReceived (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onUnitBrowserError (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onUnitBrowserResultsSet (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onUnitBrowserResultsUpdate (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onUnitCallOk (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onUnitError (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onUnitNotify (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.onUnitUpdate (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.pausePersonalMissions (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.pawnFreeAwardList (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_acceptInvite (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_assign (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_assignGroup (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_changeArena (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_changeArenaVoip (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_changeComment (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_changeGameplaysMask (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_changeOpenStatus (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_changeRoundLength (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_createDev (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_createTraining (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_declineInvite (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_join (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_kick (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_leave (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_notReady (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_ready (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_sendInvites (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_swapGroupsWithinTeam (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_swapTeams (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_swapTeamsWithinGroup (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_teamNotReady (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.prb_teamReady (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.processInvitations (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.receiveActiveArenas (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.receiveConversionResults (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.receiveMultipleOfferGifts (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.receiveNotification (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.receiveOfferGift (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.receivePrebattleRoster (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.receivePrebattles (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.receiveQueueInfo (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.receiveServerStats (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.registerWithPlayerSatisfactionMgr (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.reloadShop (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.removeEquipment (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.removeGoodie (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.requestAccountDossier (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.requestMapsTrainingInitialConfiguration (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.requestPlayerClanInfo (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.requestPlayerGlobalRating (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.requestPlayerInfo (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.requestPlayersGlobalRating (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.requestPrebattleRoster (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.requestPrebattles (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.requestPrebattlesByName (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.requestQueueInfo (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.requestServerStats (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.requestSingleToken (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.requestToken (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.requestVehicleDossier (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.requestWGMBalanceInfo (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.resetPersonalMissions (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.resyncDossiers (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.runQuest (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.selectPersonalMissions (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.sendNotificationReply (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.setEnhancement (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.setLanguage (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.setOfferBannerSeen (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.setServiceRecordCustomizations (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.showGUI (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.startWatchingReplay (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.targetBlur (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.targetFocus (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.unlockPostProgressionTree (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.update (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.updatePrebattle (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_METHOD → gui.battle_results.service.PlayerAccount.verifyFinPassword (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount — DECLARES_PROPERTY → gui.battle_results.service.PlayerAccount._prbEntity (Runtime property descriptor)
- gui.battle_results.service.PlayerAccount — INHERITS → BigWorld.Entity (Runtime class __bases__)
- gui.battle_results.service.PlayerAccount — INHERITS → ClientChat.ClientChat (Runtime class __bases__)
- gui.battle_results.service.PlayerSatisfactionRatingProcessor — DECLARES_METHOD → gui.battle_results.service.PlayerSatisfactionRatingProcessor._request (Runtime class dictionary)
- gui.battle_results.service.PlayerSatisfactionRatingProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.battle_results.service.PlayerSatisfactionRating — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.battle_results.service.PostBattleResultsStateMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.service.PremiumBonusApplier — DECLARES_METHOD → gui.battle_results.service.PremiumBonusApplier._errorHandler (Runtime class dictionary)
- gui.battle_results.service.PremiumBonusApplier — DECLARES_METHOD → gui.battle_results.service.PremiumBonusApplier._getMessagePrefix (Runtime class dictionary)
- gui.battle_results.service.PremiumBonusApplier — DECLARES_METHOD → gui.battle_results.service.PremiumBonusApplier._request (Runtime class dictionary)
- gui.battle_results.service.PremiumBonusApplier — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.battle_results.service.RegularStatsComposer — DECLARES_METHOD → gui.battle_results.service.RegularStatsComposer.onResultsPosted (Runtime class dictionary)
- gui.battle_results.service.RegularStatsComposer — INHERITS → gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- gui.battle_results.service.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.battle_results.service.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_results.service._PostBattleFakeData — DECLARES_METHOD → gui.battle_results.service._PostBattleFakeData.getVehicle (Runtime class dictionary)
- gui.battle_results.service._PostBattleFakeData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.service._PostBattleStatesObserver — DECLARES_METHOD → gui.battle_results.service._PostBattleStatesObserver.isObservingState (Runtime class dictionary)
- gui.battle_results.service._PostBattleStatesObserver — DECLARES_METHOD → gui.battle_results.service._PostBattleStatesObserver.onEnterState (Runtime class dictionary)
- gui.battle_results.service._PostBattleStatesObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.battle_results.service — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_results.service — EXPOSES_RUNTIME_INSTANCE → gui.battle_results.service._PostBattleFakeData (Instance found in module global namespace)
- gui.battle_results.service — EXPOSES_RUNTIME_INSTANCE → renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.battle_results.service — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_results.service — IMPORTS → Event (Runtime module namespace reference)
- gui.battle_results.service — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.battle_results.service — IMPORTS → gui.battle_results.context (Runtime module namespace reference)
- gui.battle_results.service — IMPORTS → gui.battle_results.emblems (Runtime module namespace reference)
- gui.battle_results.service — IMPORTS → gui.battle_results.reusable (Runtime module namespace reference)
- gui.battle_results.service — IMPORTS → gui.battle_results.stored_sorting (Runtime module namespace reference)
- gui.battle_results.service — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.battle_results.service — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.battle_results.service — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- gui.battle_results.service — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_results.service — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.battle_results.service — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_results.service — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:26Z | runtime_introspection | Read-only REPL inventory: 451 symbols and 456 relationships.
