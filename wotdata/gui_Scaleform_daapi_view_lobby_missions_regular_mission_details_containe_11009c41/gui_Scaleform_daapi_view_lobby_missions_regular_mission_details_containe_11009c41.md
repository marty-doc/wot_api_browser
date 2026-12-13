# gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:24Z
- Symbols: 121
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BATTLE_ROYALE_GROUPS_ID", 
    "EVENT_BUS_SCOPE", 
    "IBattleRoyaleController", 
    "IEventsCache", 
    "LobbySubView", 
    "MissionDetailsContainerView", 
    "MissionDetailsContainerViewMeta", 
    "QUESTS_ALIASES", 
    "absolute_import", 
    "dependency", 
    "events", 
    "getGroupPackerByContextID", 
    "isDailyQuest", 
    "isPremium", 
    "missions_helper", 
    "parseComplexToken", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.BATTLE_ROYALE_GROUPS_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache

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

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.LobbySubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "setEnvironment"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.LobbySubView.setEnvironment

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.LobbySubView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_MissionDetailsContainerView__battleRoyaleController", 
    "_MissionDetailsContainerView__getQuests", 
    "_MissionDetailsContainerView__handleDetailsClose", 
    "_MissionDetailsContainerView__isQuestInvalid", 
    "_MissionDetailsContainerView__setData", 
    "_MissionDetailsContainerView__showDQInMissionsTab", 
    "_dispose", 
    "_invalidate", 
    "_populate", 
    "closeView", 
    "eventsCache", 
    "onChangePage", 
    "onTokenBuyClick", 
    "requestMissionData", 
    "setShowDQInMissionsTab"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.MissionDetailsContainerViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._MissionDetailsContainerView__getQuests

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._MissionDetailsContainerView__handleDetailsClose

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._MissionDetailsContainerView__isQuestInvalid

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._MissionDetailsContainerView__setData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._invalidate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView.onChangePage

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView.onTokenBuyClick

- Kind: method
- Signature: (self, tokenId, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView.requestMissionData

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView.setShowDQInMissionsTab

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onTokenBuyClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BaseMissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerViewMeta.onTokenBuyClick

- Kind: method
- Signature: (self, tokenId, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.QUESTS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "BATTLE_MATTERS_VIEW_LINKAGE", 
    "BATTLE_MATTERS_VIEW_PY_ALIAS", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_LINKAGE", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_PY_ALIAS", 
    "EMPTY", 
    "FALLOUT_TILE_CHAINS_VIEW_ALIAS", 
    "FIRST_RUN", 
    "FREE_SLOTS_AND_FREE_QUESTS", 
    "LIVE_OPS_WEB_EVENTS_VIEW_LINKAGE", 
    "LIVE_OPS_WEB_EVENTS_VIEW_PY_ALIAS", 
    "MAPBOX_VIEW_LINKAGE", 
    "MAPBOX_VIEW_PY_ALIAS", 
    "MISSIONS_CATEGORIES_VIEW_LINKAGE", 
    "MISSIONS_CATEGORIES_VIEW_PY_ALIAS", 
    "MISSIONS_EVENT_BOARDS_BODY_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_CARD_RENDERER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_HEADER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_PY_ALIAS", 
    "MISSIONS_FILTER_POPOVER_ALIAS", 
    "MISSIONS_GOLD_HEADER_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_PY_ALIAS", 
    "MISSIONS_MARATHON_VIEW_LINKAGE", 
    "MISSIONS_MARATHON_VIEW_PY_ALIAS", 
    "MISSIONS_PREMIUM_BODY_LINKAGE", 
    "MISSIONS_PREMIUM_HEADER_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_PY_ALIAS", 
    "MISSIONS_TOKEN_POPOVER_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_LINKAGE", 
    "MISSIONS_VIEW_PY_ALIASES", 
    "MISSION_CARD_RENDERER_LINKAGE", 
    "MISSION_PACK_CATEGORY_HEADER_LINKAGE", 
    "MISSION_PACK_CURRENT_VEHICLE_HEADER_LINKAGE", 
    "MISSION_PACK_MARATHON_BODY_LINKAGE", 
    "MISSION_PACK_MARATHON_HEADER_LINKAGE", 
    "NEED_RECEIVED_AWARD", 
    "RENDERER_TYPE_BLOCK_TITLE", 
    "RENDERER_TYPE_QUEST", 
    "SEASON_VIEW_TAB_FALLOUT", 
    "SEASON_VIEW_TAB_RANDOM", 
    "SLOTS_COUNT", 
    "VEHICLE_SELECTOR_CAROUSEL_ALIAS", 
    "VEHICLE_SELECTOR_CAROUSEL_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.getGroupPackerByContextID

- Kind: function
- Signature: (contextID, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.isDailyQuest

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.isPremium

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.parseComplexToken

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.wg_await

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

- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.LobbySubView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.LobbySubView — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerViewMeta.onTokenBuyClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerViewMeta — INHERITS → gui.Scaleform.daapi.view.meta.BaseMissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._MissionDetailsContainerView__getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._MissionDetailsContainerView__handleDetailsClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._MissionDetailsContainerView__isQuestInvalid (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._MissionDetailsContainerView__setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView.onChangePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView.onTokenBuyClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView.requestMissionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView.setShowDQInMissionsTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView — INHERITS → gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView — INHERITS → gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.MissionDetailsContainerViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.QUESTS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view — IMPORTS → gui.Scaleform.daapi.view.lobby.missions.missions_helper (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:24Z | runtime_introspection | Read-only REPL inventory: 121 symbols and 118 relationships.
