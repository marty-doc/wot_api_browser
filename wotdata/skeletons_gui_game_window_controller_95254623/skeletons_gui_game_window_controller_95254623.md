# skeletons.gui.game_window_controller runtime API

- Module: skeletons.gui.game_window_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:01Z
- Symbols: 118
- Resources: 0

## Runtime symbols

### skeletons.gui.game_window_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "GameWindowController", 
    "IEventsCache", 
    "IGameWindowController", 
    "ILobbyContext", 
    "URLMacros", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency"
  ]
}

### skeletons.gui.game_window_controller.GameWindowController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_addListeners", 
    "_onSyncCompleted", 
    "_openWindow", 
    "_removeListeners", 
    "_showWindow", 
    "eventsCache", 
    "fini", 
    "getUrl", 
    "hideWindow", 
    "lobbyContext", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "showWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameWindowController"
  ]
}

### skeletons.gui.game_window_controller.GameWindowController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

### skeletons.gui.game_window_controller.GameWindowController._onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

### skeletons.gui.game_window_controller.GameWindowController._openWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

### skeletons.gui.game_window_controller.GameWindowController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

### skeletons.gui.game_window_controller.GameWindowController._showWindow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

### skeletons.gui.game_window_controller.GameWindowController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

### skeletons.gui.game_window_controller.GameWindowController.getUrl

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

### skeletons.gui.game_window_controller.GameWindowController.hideWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

### skeletons.gui.game_window_controller.GameWindowController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

### skeletons.gui.game_window_controller.GameWindowController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

### skeletons.gui.game_window_controller.GameWindowController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

### skeletons.gui.game_window_controller.GameWindowController.showWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

### skeletons.gui.game_window_controller.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.game_window_controller.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

### skeletons.gui.game_window_controller.IGameWindowController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getUrl", 
    "getUrl", 
    "hideWindow", 
    "showWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_window_controller.IGameWindowController._getUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IGameWindowController"
}

### skeletons.gui.game_window_controller.IGameWindowController.getUrl

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IGameWindowController"
}

### skeletons.gui.game_window_controller.IGameWindowController.hideWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IGameWindowController"
}

### skeletons.gui.game_window_controller.IGameWindowController.showWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.IGameWindowController"
}

### skeletons.gui.game_window_controller.ILobbyContext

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

### skeletons.gui.game_window_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

### skeletons.gui.game_window_controller.URLMacros

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.game_window_controller.URLMacros._getUserMacrosName

- Kind: method
- Signature: (self, macros)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.URLMacros"
}

### skeletons.gui.game_window_controller.URLMacros._replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.URLMacros"
}

### skeletons.gui.game_window_controller.URLMacros.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.URLMacros"
}

### skeletons.gui.game_window_controller.URLMacros.hasMarcos

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.URLMacros"
}

### skeletons.gui.game_window_controller.URLMacros.parse

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_window_controller.URLMacros"
}

### skeletons.gui.game_window_controller.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### skeletons.gui.game_window_controller.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.game_window_controller.GameWindowController — DECLARES_METHOD → skeletons.gui.game_window_controller.GameWindowController._addListeners (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController — DECLARES_METHOD → skeletons.gui.game_window_controller.GameWindowController._onSyncCompleted (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController — DECLARES_METHOD → skeletons.gui.game_window_controller.GameWindowController._openWindow (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController — DECLARES_METHOD → skeletons.gui.game_window_controller.GameWindowController._removeListeners (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController — DECLARES_METHOD → skeletons.gui.game_window_controller.GameWindowController._showWindow (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController — DECLARES_METHOD → skeletons.gui.game_window_controller.GameWindowController.fini (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController — DECLARES_METHOD → skeletons.gui.game_window_controller.GameWindowController.getUrl (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController — DECLARES_METHOD → skeletons.gui.game_window_controller.GameWindowController.hideWindow (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController — DECLARES_METHOD → skeletons.gui.game_window_controller.GameWindowController.onAvatarBecomePlayer (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController — DECLARES_METHOD → skeletons.gui.game_window_controller.GameWindowController.onDisconnected (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController — DECLARES_METHOD → skeletons.gui.game_window_controller.GameWindowController.onLobbyInited (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController — DECLARES_METHOD → skeletons.gui.game_window_controller.GameWindowController.showWindow (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController — INHERITS → skeletons.gui.game_control.IGameWindowController (Runtime class __bases__)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.clear (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.fini (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getActions (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getCompensation (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getEvents (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getGroups (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getItemAction (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getRentAction (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.init (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.start (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.stop (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_METHOD → skeletons.gui.game_window_controller.IEventsCache.update (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_PROPERTY → skeletons.gui.game_window_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_PROPERTY → skeletons.gui.game_window_controller.IEventsCache.isStarted (Runtime property descriptor)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_PROPERTY → skeletons.gui.game_window_controller.IEventsCache.prefetcher (Runtime property descriptor)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_PROPERTY → skeletons.gui.game_window_controller.IEventsCache.questsProgress (Runtime property descriptor)
- skeletons.gui.game_window_controller.IEventsCache — DECLARES_PROPERTY → skeletons.gui.game_window_controller.IEventsCache.waitForSync (Runtime property descriptor)
- skeletons.gui.game_window_controller.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.game_window_controller.IGameWindowController — DECLARES_METHOD → skeletons.gui.game_window_controller.IGameWindowController._getUrl (Runtime class dictionary)
- skeletons.gui.game_window_controller.IGameWindowController — DECLARES_METHOD → skeletons.gui.game_window_controller.IGameWindowController.getUrl (Runtime class dictionary)
- skeletons.gui.game_window_controller.IGameWindowController — DECLARES_METHOD → skeletons.gui.game_window_controller.IGameWindowController.hideWindow (Runtime class dictionary)
- skeletons.gui.game_window_controller.IGameWindowController — DECLARES_METHOD → skeletons.gui.game_window_controller.IGameWindowController.showWindow (Runtime class dictionary)
- skeletons.gui.game_window_controller.IGameWindowController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.clear (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.update (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_METHOD → skeletons.gui.game_window_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_PROPERTY → skeletons.gui.game_window_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- skeletons.gui.game_window_controller.ILobbyContext — DECLARES_PROPERTY → skeletons.gui.game_window_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- skeletons.gui.game_window_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.game_window_controller.URLMacros — DECLARES_METHOD → skeletons.gui.game_window_controller.URLMacros._getUserMacrosName (Runtime class dictionary)
- skeletons.gui.game_window_controller.URLMacros — DECLARES_METHOD → skeletons.gui.game_window_controller.URLMacros._replace (Runtime class dictionary)
- skeletons.gui.game_window_controller.URLMacros — DECLARES_METHOD → skeletons.gui.game_window_controller.URLMacros.clear (Runtime class dictionary)
- skeletons.gui.game_window_controller.URLMacros — DECLARES_METHOD → skeletons.gui.game_window_controller.URLMacros.hasMarcos (Runtime class dictionary)
- skeletons.gui.game_window_controller.URLMacros — DECLARES_METHOD → skeletons.gui.game_window_controller.URLMacros.parse (Runtime class dictionary)
- skeletons.gui.game_window_controller.URLMacros — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.game_window_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:01Z | runtime_introspection | Read-only REPL inventory: 118 symbols and 116 relationships.
