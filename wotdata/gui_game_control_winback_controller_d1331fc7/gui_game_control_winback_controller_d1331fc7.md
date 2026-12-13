# gui.game_control.winback_controller runtime API

- Module: gui.game_control.winback_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:12Z
- Symbols: 166
- Resources: 0

## Runtime symbols

### gui.game_control.winback_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "Configs", 
    "DEFAULT_CHAIN_VERSION", 
    "Enum", 
    "Event", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWinbackController", 
    "TOKEN_TO_REWARD_MAPPING", 
    "Winback", 
    "WinbackController", 
    "WinbackQuestTypes", 
    "_WinbackState", 
    "absolute_import", 
    "dependency", 
    "first", 
    "getIdxFromQuestID", 
    "getLanguageCode", 
    "getLevelFromSelectableToken", 
    "getNonCompensationToken", 
    "getWinbackSetting", 
    "setWinbackSetting", 
    "typing", 
    "viewvalues"
  ]
}

### gui.game_control.winback_controller.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.winback_controller.DEFAULT_CHAIN_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.winback_controller.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.winback_controller.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.Enum"
}

### gui.game_control.winback_controller.IEventsCache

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

### gui.game_control.winback_controller.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IEventsCache"
}

### gui.game_control.winback_controller.IItemsCache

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

### gui.game_control.winback_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IItemsCache"
}

### gui.game_control.winback_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IItemsCache"
}

### gui.game_control.winback_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IItemsCache"
}

### gui.game_control.winback_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IItemsCache"
}

### gui.game_control.winback_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IItemsCache"
}

### gui.game_control.winback_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IItemsCache"
}

### gui.game_control.winback_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IItemsCache"
}

### gui.game_control.winback_controller.ILobbyContext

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

### gui.game_control.winback_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.ILobbyContext"
}

### gui.game_control.winback_controller.IWinbackController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.winback_controller.IWinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

### gui.game_control.winback_controller.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

### gui.game_control.winback_controller.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

### gui.game_control.winback_controller.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

### gui.game_control.winback_controller.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

### gui.game_control.winback_controller.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

### gui.game_control.winback_controller.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

### gui.game_control.winback_controller.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

### gui.game_control.winback_controller.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

### gui.game_control.winback_controller.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

### gui.game_control.winback_controller.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

### gui.game_control.winback_controller.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

### gui.game_control.winback_controller.IWinbackController.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

### gui.game_control.winback_controller.IWinbackController.winbackPromoURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

### gui.game_control.winback_controller.IWinbackController.winbackQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.IWinbackController"
}

### gui.game_control.winback_controller.TOKEN_TO_REWARD_MAPPING

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.dict"
}

### gui.game_control.winback_controller.Winback

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_SELECTOR_SETTINGS_BULLET_SHOWN", 
    "COMPLETED_STARTING_QUEST_COUNT", 
    "INTRO_SHOWN", 
    "WINBACK_SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.winback_controller.WinbackController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "_WinbackController__addListeners", 
    "_WinbackController__clearListeners", 
    "_WinbackController__eventsCache", 
    "_WinbackController__getConfigWinbackChains", 
    "_WinbackController__getWinbackBattlesCountToken", 
    "_WinbackController__getWinbackChainToken", 
    "_WinbackController__hasAccessToken", 
    "_WinbackController__hasModeAccessToken", 
    "_WinbackController__hasPromoToken", 
    "_WinbackController__initQuestsChain", 
    "_WinbackController__itemsCache", 
    "_WinbackController__lobbyContext", 
    "_WinbackController__onServerSettingsUpdate", 
    "_WinbackController__state", 
    "_WinbackController__updateQuestsChain", 
    "_WinbackController__updateState", 
    "_WinbackController__updateWinbackSettings", 
    "fini", 
    "getPossibleQuestsNames", 
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onAccountBecomeNonPlayer", 
    "onDisconnected", 
    "onLobbyStarted", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IWinbackController"
  ]
}

### gui.game_control.winback_controller.WinbackController._WinbackController__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController._WinbackController__clearListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController._WinbackController__getConfigWinbackChains

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController._WinbackController__getWinbackBattlesCountToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController._WinbackController__getWinbackChainToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController._WinbackController__hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController._WinbackController__hasModeAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController._WinbackController__hasPromoToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController._WinbackController__initQuestsChain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController._WinbackController__onServerSettingsUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController._WinbackController__updateQuestsChain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController._WinbackController__updateState

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController._WinbackController__updateWinbackSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController.getPossibleQuestsNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController.onLobbyStarted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController.winbackPromoURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackController.winbackQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.winback_controller.WinbackController"
}

### gui.game_control.winback_controller.WinbackQuestTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPENSATION", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.winback_controller._WinbackState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "FINISHED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.winback_controller.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.winback_controller.getIdxFromQuestID

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.winback_controller.getLanguageCode

- Kind: function
- Signature: (args=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.winback_controller.getLevelFromSelectableToken

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.winback_controller.getNonCompensationToken

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.winback_controller.getWinbackSetting

- Kind: function
- Signature: (settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.winback_controller.setWinbackSetting

- Kind: function
- Signature: (settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.winback_controller.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.game_control.winback_controller.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.winback_controller.Enum — DECLARES_METHOD → gui.game_control.winback_controller.Enum._convert (Runtime class dictionary)
- gui.game_control.winback_controller.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.clear (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.fini (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getActions (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getCompensation (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getEvents (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getGroups (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getItemAction (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getRentAction (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.init (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.start (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.stop (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_METHOD → gui.game_control.winback_controller.IEventsCache.update (Runtime class dictionary)
- gui.game_control.winback_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.winback_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.game_control.winback_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.winback_controller.IEventsCache.isStarted (Runtime property descriptor)
- gui.game_control.winback_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.winback_controller.IEventsCache.prefetcher (Runtime property descriptor)
- gui.game_control.winback_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.winback_controller.IEventsCache.questsProgress (Runtime property descriptor)
- gui.game_control.winback_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.winback_controller.IEventsCache.waitForSync (Runtime property descriptor)
- gui.game_control.winback_controller.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.winback_controller.IItemsCache — DECLARES_METHOD → gui.game_control.winback_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.winback_controller.IItemsCache — DECLARES_METHOD → gui.game_control.winback_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.winback_controller.IItemsCache — DECLARES_METHOD → gui.game_control.winback_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.winback_controller.IItemsCache — DECLARES_METHOD → gui.game_control.winback_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.winback_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.winback_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.winback_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.winback_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.winback_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.winback_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.winback_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.winback_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.winback_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.winback_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.winback_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.winback_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.winback_controller.IWinbackController — DECLARES_METHOD → gui.game_control.winback_controller.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController — DECLARES_METHOD → gui.game_control.winback_controller.IWinbackController.getQuestType (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController — DECLARES_METHOD → gui.game_control.winback_controller.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController — DECLARES_METHOD → gui.game_control.winback_controller.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController — DECLARES_METHOD → gui.game_control.winback_controller.IWinbackController.isEnabled (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController — DECLARES_METHOD → gui.game_control.winback_controller.IWinbackController.isFinished (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController — DECLARES_METHOD → gui.game_control.winback_controller.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController — DECLARES_METHOD → gui.game_control.winback_controller.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController — DECLARES_METHOD → gui.game_control.winback_controller.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController — DECLARES_METHOD → gui.game_control.winback_controller.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController — DECLARES_METHOD → gui.game_control.winback_controller.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController — DECLARES_METHOD → gui.game_control.winback_controller.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.game_control.winback_controller.IWinbackController — DECLARES_PROPERTY → gui.game_control.winback_controller.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.game_control.winback_controller.IWinbackController — DECLARES_PROPERTY → gui.game_control.winback_controller.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.game_control.winback_controller.IWinbackController — DECLARES_PROPERTY → gui.game_control.winback_controller.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.game_control.winback_controller.IWinbackController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController._WinbackController__addListeners (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController._WinbackController__clearListeners (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController._WinbackController__getConfigWinbackChains (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController._WinbackController__getWinbackBattlesCountToken (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController._WinbackController__getWinbackChainToken (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController._WinbackController__hasAccessToken (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController._WinbackController__hasModeAccessToken (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController._WinbackController__hasPromoToken (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController._WinbackController__initQuestsChain (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController._WinbackController__onServerSettingsUpdate (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController._WinbackController__updateQuestsChain (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController._WinbackController__updateState (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController._WinbackController__updateWinbackSettings (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController.fini (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController.getPossibleQuestsNames (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController.getQuestIdx (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController.getQuestType (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController.isEnabled (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController.isFinished (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController.isModeAvailable (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController.isPromoEnabled (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController.isWinbackQuest (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController.onDisconnected (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_METHOD → gui.game_control.winback_controller.WinbackController.parseOfferToken (Runtime class dictionary)
- gui.game_control.winback_controller.WinbackController — DECLARES_PROPERTY → gui.game_control.winback_controller.WinbackController.winbackConfig (Runtime property descriptor)
- gui.game_control.winback_controller.WinbackController — DECLARES_PROPERTY → gui.game_control.winback_controller.WinbackController.winbackPromoURL (Runtime property descriptor)
- gui.game_control.winback_controller.WinbackController — DECLARES_PROPERTY → gui.game_control.winback_controller.WinbackController.winbackQuests (Runtime property descriptor)
- gui.game_control.winback_controller.WinbackController — INHERITS → skeletons.gui.game_control.IWinbackController (Runtime class __bases__)
- gui.game_control.winback_controller.WinbackQuestTypes — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.winback_controller.Winback — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.winback_controller._WinbackState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.winback_controller — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.winback_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.winback_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:56Z | runtime_introspection | Read-only REPL inventory: 166 symbols and 158 relationships.
