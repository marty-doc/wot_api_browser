# gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow runtime API

- Module: gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:09Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ArenaType", 
    "ArenasCache", 
    "CONFIG_KEYS_FOR_UPDATE", 
    "Configs", 
    "EVENT_BUS_SCOPE", 
    "IItemsCache", 
    "ILobbyContext", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "PREBATTLE_TYPE", 
    "R", 
    "TrainingSettingsWindow", 
    "TrainingWindowMeta", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "events", 
    "gameplay_ctx", 
    "getAllTrainingRoomHandlers", 
    "getArenaImage", 
    "getTrainingBattleRoundLimits", 
    "getTrainingRoomHandler", 
    "prbEntityProperty", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ArenasCache__getArenaTypeName", 
    "_ArenasCache__getHandlerForArenaTypeName", 
    "_ArenasCache__isArenaSuitableForTraining", 
    "_ArenasCache__lobbyCtx", 
    "build", 
    "cache", 
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache._ArenasCache__getArenaTypeName

- Kind: method
- Signature: (self, arena)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache._ArenasCache__getHandlerForArenaTypeName

- Kind: method
- Signature: (self, arenaTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache._ArenasCache__isArenaSuitableForTraining

- Kind: method
- Signature: (self, arena)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache.build

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache.cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.Configs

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_TrainingSettingsWindow__isDescriptionEnabled", 
    "_TrainingSettingsWindow__lobbyContext", 
    "_TrainingSettingsWindow__onServerSettingsChange", 
    "_TrainingSettingsWindow__updateVO", 
    "_dispose", 
    "_populate", 
    "getInfo", 
    "itemsCache", 
    "onWindowClose", 
    "prbEntity", 
    "updateTrainingRoom"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow._TrainingSettingsWindow__isDescriptionEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow._TrainingSettingsWindow__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow._TrainingSettingsWindow__updateVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow.getInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow.updateTrainingRoom

- Kind: method
- Signature: (self, key, time, isPrivate, description)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setDataS", 
    "updateTrainingRoom"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingWindowMeta.as_setDataS

- Kind: method
- Signature: (self, info, mapsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingWindowMeta.updateTrainingRoom

- Kind: method
- Signature: (self, key, time, isPrivate, description)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.getAllTrainingRoomHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.getArenaImage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.getTrainingBattleRoundLimits

- Kind: function
- Signature: (accountAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.getTrainingRoomHandler

- Kind: function
- Signature: (guiType=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.viewitems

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

- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache._ArenasCache__getArenaTypeName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache._ArenasCache__getHandlerForArenaTypeName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache._ArenasCache__isArenaSuitableForTraining (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache.build (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache.cache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow._TrainingSettingsWindow__isDescriptionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow._TrainingSettingsWindow__onServerSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow._TrainingSettingsWindow__updateVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow.getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow.updateTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow.prbEntity (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow — INHERITS → gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingWindowMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingWindowMeta.updateTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow — IMPORTS → ArenaType (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow — IMPORTS → account_helpers.gameplay_ctx (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:09Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 70 relationships.
