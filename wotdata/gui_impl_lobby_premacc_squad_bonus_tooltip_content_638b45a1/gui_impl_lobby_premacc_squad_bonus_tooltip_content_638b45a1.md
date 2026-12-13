# gui.impl.lobby.premacc.squad_bonus_tooltip_content runtime API

- Module: gui.impl.lobby.premacc.squad_bonus_tooltip_content
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:40Z
- Symbols: 137
- Resources: 0

## Runtime symbols

### gui.impl.lobby.premacc.squad_bonus_tooltip_content

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BonusState", 
    "IEventsCache", 
    "IHangarGuiController", 
    "ILobbyContext", 
    "R", 
    "SquadBonusTooltipContent", 
    "SquadBonusTooltipContentModel", 
    "SquadBonusTooltipType", 
    "ViewImpl", 
    "ViewSettings", 
    "_floatToPercents", 
    "_getHeaderInfoTooltipType", 
    "dependency"
  ]
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.BonusState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "NO_BONUS", 
    "PREM_CREDITS_BONUS", 
    "SQUAD_CREDITS_BONUS", 
    "XP_BONUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache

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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.currentGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.dynamicEconomics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.sfController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext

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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_SquadBonusTooltipContent__eventsCache", 
    "_SquadBonusTooltipContent__hangarGuiCtrl", 
    "_SquadBonusTooltipContent__lobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getBattleType", 
    "getCreditsBonusWithPremium", 
    "getCreditsBonusWithoutPremium", 
    "getExperienceBonus", 
    "getType", 
    "setBattleType", 
    "setCreditsBonusWithPremium", 
    "setCreditsBonusWithoutPremium", 
    "setExperienceBonus", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getBattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getCreditsBonusWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getCreditsBonusWithoutPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getExperienceBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setBattleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setCreditsBonusWithPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setCreditsBonusWithoutPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setExperienceBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "COMMON", 
    "SIMPLE", 
    "SIMPLEWITHBONUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content._floatToPercents

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content._getHeaderInfoTooltipType

- Kind: function
- Signature: (bonusState)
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

- gui.impl.lobby.premacc.squad_bonus_tooltip_content.BonusState — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.sfController (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel._initialize (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getBattleType (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getCreditsBonusWithPremium (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getCreditsBonusWithoutPremium (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getExperienceBonus (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getType (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setBattleType (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setCreditsBonusWithPremium (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setCreditsBonusWithoutPremium (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setExperienceBonus (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setType (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent._onLoading (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:02:02Z | runtime_introspection | Read-only REPL inventory: 137 symbols and 137 relationships.
