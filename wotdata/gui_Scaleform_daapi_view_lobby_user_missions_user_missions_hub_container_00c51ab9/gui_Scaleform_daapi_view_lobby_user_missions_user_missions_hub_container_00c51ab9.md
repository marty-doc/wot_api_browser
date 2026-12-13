# gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:09Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "AccountSettings", 
    "EVENT_BUS_SCOPE", 
    "MISSIONS_PAGE", 
    "MissionsEvent", 
    "QUESTS_ALIASES", 
    "R", 
    "TabId", 
    "USERMISSSIONS_ALIASES", 
    "UserMissionsEvent", 
    "UserMissionsHubContainerView", 
    "UserMissionsHubContainerViewMeta", 
    "absolute_import", 
    "backport", 
    "getLobbyStateMachine", 
    "hideMissionDetails", 
    "missions_group_packers", 
    "showMissionDetails", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.MISSIONS_PAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.MissionsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ON_ACTIVATE", 
    "ON_DEACTIVATE", 
    "ON_FILTER_CHANGED", 
    "ON_FILTER_CLOSED", 
    "ON_GROUPS_DATA_CHANGED", 
    "ON_TAB_CHANGED", 
    "PAGE_INVALIDATE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.QUESTS_ALIASES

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

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.TabId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BASIC", 
    "CHALLENGES", 
    "COMMON", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.TabId._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.TabId"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.USERMISSSIONS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "USER_MISSIONS_HUB_CONTENT_INJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CHANGE_CONTENT_LAYOUT", 
    "CHANGE_TAB", 
    "TRANSITION_TO_MISSION"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_UserMissionsHubContainerView__filterApplied", 
    "_UserMissionsHubContainerView__onChangeContentLayout", 
    "_UserMissionsHubContainerView__onChangeTab", 
    "_UserMissionsHubContainerView__onFilterChanged", 
    "_UserMissionsHubContainerView__onFilterClosed", 
    "_UserMissionsHubContainerView__onShowTab", 
    "_UserMissionsHubContainerView__onTransitionToMission", 
    "_UserMissionsHubContainerView__showMission", 
    "_UserMissionsHubContainerView__updateFilterLabel", 
    "_dispose", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "onClose", 
    "registerFlashComponent", 
    "resetFilters"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.UserMissionsHubContainerViewMeta.UserMissionsHubContainerViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__filterApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onChangeContentLayout

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onChangeTab

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onFilterChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onFilterClosed

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onShowTab

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onTransitionToMission

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__showMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__updateFilterLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView.resetFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "as_blinkFilterCounterS", 
    "as_setBackgroundS", 
    "as_showFilterCounterS", 
    "as_updateCommonMissionsTabPositionS", 
    "as_updateCommonMissionsTabVisibilityS", 
    "onClose", 
    "resetFilters"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.as_blinkFilterCounterS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.as_setBackgroundS

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.as_showFilterCounterS

- Kind: method
- Signature: (self, countText, isFilterApplied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.as_updateCommonMissionsTabPositionS

- Kind: method
- Signature: (self, posY, maxHeight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.as_updateCommonMissionsTabVisibilityS

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.resetFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.getLobbyStateMachine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.hideMissionDetails

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.showMissionDetails

- Kind: function
- Signature: (missionID, groupID)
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

- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.MissionsEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.QUESTS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.TabId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.TabId._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.TabId — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.USERMISSSIONS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.as_blinkFilterCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.as_setBackgroundS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.as_showFilterCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.as_updateCommonMissionsTabPositionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.as_updateCommonMissionsTabVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.resetFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__filterApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onChangeContentLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onChangeTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onFilterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onFilterClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onShowTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onTransitionToMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__showMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__updateFilterLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView.resetFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView — INHERITS → gui.Scaleform.daapi.view.meta.UserMissionsHubContainerViewMeta.UserMissionsHubContainerViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view — IMPORTS → gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:09Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 90 relationships.
