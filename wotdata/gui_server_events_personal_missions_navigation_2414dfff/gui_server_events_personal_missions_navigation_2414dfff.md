# gui.server_events.personal_missions_navigation runtime API

- Module: gui.server_events.personal_missions_navigation
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:56Z
- Symbols: 123
- Resources: 0

## Runtime symbols

### gui.server_events.personal_missions_navigation

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "EventSystemEntity", 
    "IEventsCache", 
    "ILobbyContext", 
    "PM_BRANCH", 
    "PM_SWITCHES", 
    "PersonalMissionsNavigation", 
    "SOUNDS", 
    "WWISE", 
    "_PMNavigationInfo", 
    "dependency", 
    "methodcaller"
  ]
}

### gui.server_events.personal_missions_navigation.EventSystemEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "addListener", 
    "addRestriction", 
    "fireEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity"
  ]
}

### gui.server_events.personal_missions_navigation.EventSystemEntity.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.EventSystemEntity"
}

### gui.server_events.personal_missions_navigation.EventSystemEntity.addRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.EventSystemEntity"
}

### gui.server_events.personal_missions_navigation.EventSystemEntity.fireEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.EventSystemEntity"
}

### gui.server_events.personal_missions_navigation.EventSystemEntity.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.EventSystemEntity"
}

### gui.server_events.personal_missions_navigation.EventSystemEntity.removeRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.EventSystemEntity"
}

### gui.server_events.personal_missions_navigation.IEventsCache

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

### gui.server_events.personal_missions_navigation.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

### gui.server_events.personal_missions_navigation.ILobbyContext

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

### gui.server_events.personal_missions_navigation.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

### gui.server_events.personal_missions_navigation.PM_BRANCH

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

### gui.server_events.personal_missions_navigation.PM_SWITCHES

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

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_PersonalMissionsNavigation__navigationInfo", 
    "_PersonalMissionsNavigation__onProgressUpdated", 
    "_PersonalMissionsNavigation__setWWISEGlobal", 
    "_dispose", 
    "_eventsCache", 
    "_lobbyCtx", 
    "_onSettingsChanged", 
    "_populate", 
    "getBranch", 
    "getChain", 
    "getChainID", 
    "getOperation", 
    "getOperationID", 
    "setBranch", 
    "setChainID", 
    "setOperationID"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation._PersonalMissionsNavigation__onProgressUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation._PersonalMissionsNavigation__setWWISEGlobal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.getBranch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.getChain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.getChainID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.getOperationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.setBranch

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.setChainID

- Kind: method
- Signature: (self, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.setOperationID

- Kind: method
- Signature: (self, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

### gui.server_events.personal_missions_navigation.SOUNDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "AMBIENT", 
    "AWARD_LIST_AWARD_WINDOW", 
    "AWARD_WINDOW", 
    "BRANCH_DEFAULT", 
    "BRANCH_SELECTED", 
    "CHAIN_NAV_CLICK", 
    "COMMON_SOUND_SPACE", 
    "FIRST_RUN_AWARD_APPEARANCE", 
    "FOUR_AWARD_LISTS_RECEIVED", 
    "FREE_AWARD_LIST_SPENT", 
    "MAX_MISSIONS_ZOOM", 
    "MIN_MISSIONS_ZOOM", 
    "MUSIC", 
    "ONE_AWARD_LIST_RECEIVED", 
    "ONE_AWARD_LIST_RECEIVED_CONFIRM", 
    "OPERATION_NAV_CLICK", 
    "OPERATION_NAV_CLICK_ANIMATION", 
    "REGION_CLICK", 
    "RTCP_DEBRIS_CONTROL", 
    "RTCP_MISSIONS_NUMBER", 
    "RTCP_MISSIONS_ZOOM", 
    "RTCP_MISSION_BRANCH", 
    "RTCP_OVERLAY", 
    "STATE_PLACE", 
    "STATE_PLACE_GARAGE", 
    "STATE_PLACE_MISSIONS", 
    "TANK_AWARD_WINDOW", 
    "WOMAN_AWARD_WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.server_events.personal_missions_navigation._PMNavigationInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_DEFAULT_OPERATIONS", 
    "getBranchID", 
    "getChainID", 
    "getOperationID", 
    "setBranchID", 
    "setChainID", 
    "setOperationID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.personal_missions_navigation._PMNavigationInfo.getBranchID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation._PMNavigationInfo"
}

### gui.server_events.personal_missions_navigation._PMNavigationInfo.getChainID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation._PMNavigationInfo"
}

### gui.server_events.personal_missions_navigation._PMNavigationInfo.getOperationID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation._PMNavigationInfo"
}

### gui.server_events.personal_missions_navigation._PMNavigationInfo.setBranchID

- Kind: method
- Signature: (self, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation._PMNavigationInfo"
}

### gui.server_events.personal_missions_navigation._PMNavigationInfo.setChainID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation._PMNavigationInfo"
}

### gui.server_events.personal_missions_navigation._PMNavigationInfo.setOperationID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_navigation._PMNavigationInfo"
}

### gui.server_events.personal_missions_navigation.methodcaller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

methodcaller(name, ...) --> methodcaller object

Return a callable object that calls the given method on its operand.
After f = methodcaller('name'), the call f(r) returns r.name().
After g = methodcaller('name', 'date', foo=1), the call g(r) returns
r.name('date', foo=1).

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.server_events.personal_missions_navigation.EventSystemEntity — DECLARES_METHOD → gui.server_events.personal_missions_navigation.EventSystemEntity.addListener (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.EventSystemEntity — DECLARES_METHOD → gui.server_events.personal_missions_navigation.EventSystemEntity.addRestriction (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.EventSystemEntity — DECLARES_METHOD → gui.server_events.personal_missions_navigation.EventSystemEntity.fireEvent (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.EventSystemEntity — DECLARES_METHOD → gui.server_events.personal_missions_navigation.EventSystemEntity.removeListener (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.EventSystemEntity — DECLARES_METHOD → gui.server_events.personal_missions_navigation.EventSystemEntity.removeRestriction (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.EventSystemEntity — INHERITS → gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.init (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.start (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_METHOD → gui.server_events.personal_missions_navigation.IEventsCache.update (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_PROPERTY → gui.server_events.personal_missions_navigation.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_PROPERTY → gui.server_events.personal_missions_navigation.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_PROPERTY → gui.server_events.personal_missions_navigation.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_PROPERTY → gui.server_events.personal_missions_navigation.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.personal_missions_navigation.IEventsCache — DECLARES_PROPERTY → gui.server_events.personal_missions_navigation.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.personal_missions_navigation.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.clear (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.update (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_navigation.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_PROPERTY → gui.server_events.personal_missions_navigation.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.server_events.personal_missions_navigation.ILobbyContext — DECLARES_PROPERTY → gui.server_events.personal_missions_navigation.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.server_events.personal_missions_navigation.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_navigation.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.server_events.personal_missions_navigation.PM_SWITCHES — INHERITS → potapov_quests.PQ_SWITCHES (Runtime class __bases__)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation — DECLARES_METHOD → gui.server_events.personal_missions_navigation.PersonalMissionsNavigation._PersonalMissionsNavigation__onProgressUpdated (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation — DECLARES_METHOD → gui.server_events.personal_missions_navigation.PersonalMissionsNavigation._PersonalMissionsNavigation__setWWISEGlobal (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation — DECLARES_METHOD → gui.server_events.personal_missions_navigation.PersonalMissionsNavigation._dispose (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation — DECLARES_METHOD → gui.server_events.personal_missions_navigation.PersonalMissionsNavigation._onSettingsChanged (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation — DECLARES_METHOD → gui.server_events.personal_missions_navigation.PersonalMissionsNavigation._populate (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation — DECLARES_METHOD → gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.getBranch (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation — DECLARES_METHOD → gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.getChain (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation — DECLARES_METHOD → gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.getChainID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation — DECLARES_METHOD → gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.getOperation (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation — DECLARES_METHOD → gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.getOperationID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation — DECLARES_METHOD → gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.setBranch (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation — DECLARES_METHOD → gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.setChainID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation — DECLARES_METHOD → gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.setOperationID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.server_events.personal_missions_navigation.SOUNDS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.personal_missions_navigation._PMNavigationInfo — DECLARES_METHOD → gui.server_events.personal_missions_navigation._PMNavigationInfo.getBranchID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation._PMNavigationInfo — DECLARES_METHOD → gui.server_events.personal_missions_navigation._PMNavigationInfo.getChainID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation._PMNavigationInfo — DECLARES_METHOD → gui.server_events.personal_missions_navigation._PMNavigationInfo.getOperationID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation._PMNavigationInfo — DECLARES_METHOD → gui.server_events.personal_missions_navigation._PMNavigationInfo.setBranchID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation._PMNavigationInfo — DECLARES_METHOD → gui.server_events.personal_missions_navigation._PMNavigationInfo.setChainID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation._PMNavigationInfo — DECLARES_METHOD → gui.server_events.personal_missions_navigation._PMNavigationInfo.setOperationID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation._PMNavigationInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_navigation.methodcaller — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_navigation — IMPORTS → WWISE (Runtime module namespace reference)
- gui.server_events.personal_missions_navigation — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:56Z | runtime_introspection | Read-only REPL inventory: 123 symbols and 124 relationships.
