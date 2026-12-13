# gui.impl.lobby.prestige.prestige_hangar_entry_point_view runtime API

- Module: gui.impl.lobby.prestige.prestige_hangar_entry_point_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:40Z
- Symbols: 86
- Resources: 0

## Runtime symbols

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "Configs", 
    "DEFAULT_PRESTIGE", 
    "IItemsCache", 
    "ILobbyContext", 
    "PrestigeHangarEntryPointModel", 
    "PrestigeHangarEntryPointView", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "dependency", 
    "fillPrestigeEmblemModel", 
    "g_currentVehicle", 
    "getCurrentProgress", 
    "getVehiclePrestige", 
    "logging", 
    "showPrestigeVehicleStats"
  ]
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.Configs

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

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.DEFAULT_PRESTIGE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "currentLevel", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "remainingPoints", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache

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

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext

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

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "onShowInfo"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.prestige.prestige_base_model.PrestigeBaseModel"
  ]
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointModel"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_PrestigeHangarEntryPointView__itemsCache", 
    "_PrestigeHangarEntryPointView__lobbyContext", 
    "_PrestigeHangarEntryPointView__onCurrentVehicleChanged", 
    "_PrestigeHangarEntryPointView__onServerSettingsChange", 
    "_PrestigeHangarEntryPointView__onShowInfoClick", 
    "_PrestigeHangarEntryPointView__onSyncCompleted", 
    "_PrestigeHangarEntryPointView__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onCurrentVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onShowInfoClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onSyncCompleted

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewFlags"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl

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

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings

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

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view._logger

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

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.fillPrestigeEmblemModel

- Kind: function
- Signature: (model, level, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.getCurrentProgress

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.getVehiclePrestige

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.showPrestigeVehicleStats

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointModel — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointModel._initialize (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointModel — INHERITS → gui.impl.gen.view_models.views.lobby.prestige.prestige_base_model.PrestigeBaseModel (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onCurrentVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onShowInfoClick (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__updateModel (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._getEvents (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._onLoading (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView.viewModel (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view — EXPOSES_RUNTIME_INSTANCE → gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut (Instance found in module global namespace)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:02:06Z | runtime_introspection | Read-only REPL inventory: 86 symbols and 85 relationships.
