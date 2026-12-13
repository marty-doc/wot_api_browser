# gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher runtime API

- Module: gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:54Z
- Symbols: 85
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "Configs", 
    "IItemsCache", 
    "ILobbyContext", 
    "IMapboxController", 
    "LimitedLevelVehiclesWatcher", 
    "MapboxVehiclesWatcher", 
    "RestrictedVehiclesWatcher", 
    "chain", 
    "dependency", 
    "server_settings"
  ]
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.Configs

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

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache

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

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext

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

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.addProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.forceUpdateProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.handleSurveyCompleted

- Kind: method
- Signature: (self, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.selectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.surveyManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_LimitedLevelVehiclesWatcher__itemsCache", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getValidLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_MapboxVehiclesWatcher__itemsCache", 
    "_MapboxVehiclesWatcher__lobbyContext", 
    "_MapboxVehiclesWatcher__mapboxCtrl", 
    "_MapboxVehiclesWatcher__onServerSettingsChanged", 
    "_getForbiddenVehicleClasses", 
    "_getForbiddenVehicleTypes", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
  ]
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher._MapboxVehiclesWatcher__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher._getForbiddenVehicleClasses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher._getForbiddenVehicleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher._getValidLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_RestrictedVehiclesWatcher__itemsCache", 
    "_getAllowedVehicleTypes", 
    "_getForbiddenVehicleClasses", 
    "_getForbiddenVehicleTypes", 
    "_getUnsuitableVehicles", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getAllowedVehicleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleClasses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.fini (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.init (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.update (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.items (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.clear (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.update (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.isActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.showSurvey (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.surveyManager (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getValidLevels (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher._MapboxVehiclesWatcher__onServerSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher._getForbiddenVehicleClasses (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher._getForbiddenVehicleTypes (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher._getValidLevels (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher.start (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleClasses (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleTypes (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher — IMPORTS → helpers.server_settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:54Z | runtime_introspection | Read-only REPL inventory: 85 symbols and 88 relationships.
