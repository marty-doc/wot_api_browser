# gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget runtime API

- Module: gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:03Z
- Symbols: 199
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ExtendedTextTooltip", 
    "IEventsCache", 
    "ILobbyContext", 
    "ISettingsCore", 
    "MIN_PM_POINTS", 
    "OperationStatus", 
    "PM_BRANCH", 
    "PM_SWITCHES", 
    "PersonalMission3", 
    "PersonalMissionsModel", 
    "PersonalMissionsWindgetPresenter", 
    "R", 
    "State", 
    "ViewComponent", 
    "_NEXT_OP_AVAILABLE", 
    "_OP_NOT_COMPLETE", 
    "absolute_import", 
    "dependency", 
    "first", 
    "getBranchesSortedPmOperations", 
    "getCheckedPMPointsKey", 
    "getCurrentOperationLastInstalledDetail", 
    "getDetailNameByToken", 
    "getDetailedOperationStatus", 
    "getPersonalMissionData", 
    "getVehicleDetails", 
    "setPersonalMissionData", 
    "showPersonalMissionCampaignSelectorWindow", 
    "showPersonalMissionMainWindow", 
    "typing"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ExtendedTextTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ExtendedTextTooltip__stringifyKwargs", 
    "_ExtendedTextTooltip__text", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ExtendedTextTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ExtendedTextTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ExtendedTextTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ExtendedTextTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache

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

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext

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

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.MIN_PM_POINTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.OperationStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ACTIVE", 
    "AVAILABLE", 
    "CAMPAIGN_FINISHED", 
    "COMPLETED", 
    "NEXT_OPERATION_AVAILABLE", 
    "NOT_ALL_COMPLETED", 
    "NOT_ALL_COMPLETED_WITH_HONOR", 
    "PAUSED", 
    "PRECEDING_OPERATION_NOT_COMPLETED", 
    "REQUIRES_VEHICLE", 
    "VEHICLE_IS_IN_BATTLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PM_BRANCH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PM_SWITCHES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_SWITCHES"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMission3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CHECKED_PM3_POINTS", 
    "INTRO", 
    "INTRO_OP_10", 
    "INTRO_OP_8", 
    "INTRO_OP_9", 
    "LAST_FULL_COMPLETED_OP", 
    "PART_NO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_initialize", 
    "getAllOperationsCompleted", 
    "getCampaignName", 
    "getCurrentOperationId", 
    "getCurrentOperationName", 
    "getCurrentProgress", 
    "getDetailId", 
    "getNextOperationId", 
    "getNextOperationName", 
    "getPreviousProgress", 
    "getStageNumber", 
    "getState", 
    "getTotalProgress", 
    "getVehicleName", 
    "goToCampaigns", 
    "goToOperation", 
    "setAllOperationsCompleted", 
    "setCampaignName", 
    "setCurrentOperationId", 
    "setCurrentOperationName", 
    "setCurrentProgress", 
    "setDetailId", 
    "setNextOperationId", 
    "setNextOperationName", 
    "setPreviousProgress", 
    "setStageNumber", 
    "setState", 
    "setTotalProgress", 
    "setVehicleName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getAllOperationsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getCampaignName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getCurrentOperationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getCurrentOperationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getDetailId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getNextOperationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getNextOperationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getPreviousProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getStageNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getTotalProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setAllOperationsCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setCampaignName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setCurrentOperationId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setCurrentOperationName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setCurrentProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setDetailId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setNextOperationId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setNextOperationName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setPreviousProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setStageNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setTotalProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_PersonalMissionsWindgetPresenter__eventsCache", 
    "_PersonalMissionsWindgetPresenter__fillDetailProgress", 
    "_PersonalMissionsWindgetPresenter__fillModel", 
    "_PersonalMissionsWindgetPresenter__findAndUnpackFirstInProgressOperation", 
    "_PersonalMissionsWindgetPresenter__findAndUnpackNextOpIfNoCurrent", 
    "_PersonalMissionsWindgetPresenter__goToCampaigns", 
    "_PersonalMissionsWindgetPresenter__goToOperation", 
    "_PersonalMissionsWindgetPresenter__lobbyContext", 
    "_PersonalMissionsWindgetPresenter__onCacheSyncCompleted", 
    "_PersonalMissionsWindgetPresenter__onServerSettingsChanged", 
    "_PersonalMissionsWindgetPresenter__settingsCore", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__fillDetailProgress

- Kind: method
- Signature: (self, model, operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__findAndUnpackFirstInProgressOperation

- Kind: method
- Signature: (self, opsByID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__findAndUnpackNextOpIfNoCurrent

- Kind: method
- Signature: (self, isWithoutAwardListBranchActivated, opsByID, unpackedOp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__goToCampaigns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__goToOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__onCacheSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CAMPAIGN_NOT_ACTIVATED", 
    "COMPLETED", 
    "COMPLETED_WITH_HONORS", 
    "IN_PROGRESS", 
    "IN_PROGRESS_FOR_HONORS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget._NEXT_OP_AVAILABLE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "__objclass__", 
      "type": "enum.EnumMeta"
    }, 
    {
      "name": "_value_", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_name_", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.operation_status_model.OperationStatus"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.getBranchesSortedPmOperations

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.getCheckedPMPointsKey

- Kind: function
- Signature: (branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.getCurrentOperationLastInstalledDetail

- Kind: function
- Signature: (operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.getDetailNameByToken

- Kind: function
- Signature: (token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.getDetailedOperationStatus

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.getPersonalMissionData

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.getVehicleDetails

- Kind: function
- Signature: (operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.setPersonalMissionData

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.showPersonalMissionCampaignSelectorWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.showPersonalMissionMainWindow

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

- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ExtendedTextTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ExtendedTextTooltip — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ExtendedTextTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.OperationStatus — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PM_SWITCHES — INHERITS → potapov_quests.PQ_SWITCHES (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMission3 — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getAllOperationsCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getCampaignName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getCurrentOperationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getCurrentOperationName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getDetailId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getNextOperationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getNextOperationName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getPreviousProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getStageNumber (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getTotalProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getVehicleName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setAllOperationsCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setCampaignName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setCurrentOperationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setCurrentOperationName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setDetailId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setNextOperationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setNextOperationName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setPreviousProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setStageNumber (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setTotalProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setVehicleName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__fillDetailProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__fillModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__findAndUnpackFirstInProgressOperation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__findAndUnpackNextOpIfNoCurrent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__goToCampaigns (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__goToOperation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__onCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.State — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget — EXPOSES_RUNTIME_INSTANCE → gui.impl.gen.view_models.views.lobby.personal_missions_30.operation_status_model.OperationStatus (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:03Z | runtime_introspection | Read-only REPL inventory: 199 symbols and 188 relationships.
