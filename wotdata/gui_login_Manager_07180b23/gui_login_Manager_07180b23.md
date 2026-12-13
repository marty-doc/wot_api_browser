# gui.login.Manager runtime API

- Module: gui.login.Manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:22Z
- Symbols: 205
- Resources: 0

## Runtime symbols

### gui.login.Manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "AUTO_LOGIN_QUERY_ENABLED", 
    "AUTO_LOGIN_QUERY_URL", 
    "BigWorld", 
    "CONNECTION_METHOD", 
    "DevelopmentServers", 
    "Event", 
    "GAME", 
    "GUI_SETTINGS", 
    "IConnectionManager", 
    "ILobbyContext", 
    "ILoginManager", 
    "ISettingsCore", 
    "LOGIN_STATUS", 
    "LOG_DEBUG", 
    "Manager", 
    "ONE_MINUTE", 
    "Preferences", 
    "SYSTEM_MESSAGES", 
    "Servers", 
    "Settings", 
    "SoftException", 
    "SystemMessages", 
    "WGC", 
    "Waiting", 
    "_LIMIT_LOGIN_COUNT", 
    "_PERIPHERY_DEFAULT_LIFETIME", 
    "_WgcModeManager", 
    "_logger", 
    "_ms", 
    "constants", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_playerEvents", 
    "g_preDefinedHosts", 
    "logging", 
    "makeHtmlString", 
    "pickle", 
    "time", 
    "typing"
  ]
}

### gui.login.Manager.AUTO_LOGIN_QUERY_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.login.Manager.AUTO_LOGIN_QUERY_URL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.login.Manager.CONNECTION_METHOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BASIC", 
    "TOKEN", 
    "TOKEN2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.login.Manager.DevelopmentServers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "fini", 
    "updateServerList"
  ], 
  "bases": [
    "gui.login.Servers.Servers"
  ]
}

### gui.login.Manager.DevelopmentServers.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.DevelopmentServers"
}

### gui.login.Manager.DevelopmentServers.updateServerList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.DevelopmentServers"
}

### gui.login.Manager.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.login.Manager.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Event"
}

### gui.login.Manager.GAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.login.Manager.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.login.Manager.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.login.Manager.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.IConnectionManager"
}

### gui.login.Manager.ILobbyContext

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

### gui.login.Manager.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILobbyContext"
}

### gui.login.Manager.ILoginManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.login.Manager.ILoginManager.addOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ILoginManager.checkWgcCouldRetry

- Kind: method
- Signature: (self, loginStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ILoginManager.clearPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ILoginManager.clearToken2Preference

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ILoginManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ILoginManager.getAvailableSocialNetworks

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ILoginManager.getPreference

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ILoginManager.getWgcPublication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ILoginManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ILoginManager.initiateLogin

- Kind: method
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ILoginManager.initiateRelogin

- Kind: method
- Signature: (self, login, token2, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ILoginManager.initiateSocialLogin

- Kind: method
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ILoginManager.isWgcSteam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ILoginManager.removeOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ILoginManager.servers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ILoginManager.stopWgc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ILoginManager.tryPrepareWGCLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ILoginManager.tryWgcLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ILoginManager.wgcAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ILoginManager.writePeripheryLifetime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ILoginManager.writePreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ILoginManager"
}

### gui.login.Manager.ISettingsCore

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

### gui.login.Manager.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.ISettingsCore"
}

### gui.login.Manager.LOGIN_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ALREADY_ONLINE_LOCALLY", 
    "CANCELLED", 
    "CONNECTION_FAILED", 
    "DNS_LOOKUP_FAILED", 
    "LOGGED_ON", 
    "LOGGED_ON_OFFLINE", 
    "LOGIN_BAD_PROTOCOL_VERSION", 
    "LOGIN_CUSTOM_DEFINED_ERROR", 
    "LOGIN_REJECTED_ALREADY_LOGGED_IN", 
    "LOGIN_REJECTED_BAD_DIGEST", 
    "LOGIN_REJECTED_BAN", 
    "LOGIN_REJECTED_DB_GENERAL_FAILURE", 
    "LOGIN_REJECTED_DB_NOT_READY", 
    "LOGIN_REJECTED_ILLEGAL_CHARACTERS", 
    "LOGIN_REJECTED_INVALID_PASSWORD", 
    "LOGIN_REJECTED_NO_SUCH_USER", 
    "LOGIN_REJECTED_RATE_LIMITED", 
    "LOGIN_REJECTED_SERVER_NOT_READY", 
    "NOT_SET", 
    "SESSION_END", 
    "UNKNOWN_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.login.Manager.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.login.Manager.Manager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_Manager__dumpUserName", 
    "_Manager__onServerSettingsChanged", 
    "_getHost", 
    "_onLoggedOn", 
    "_onRejected", 
    "_onWGCInitiated", 
    "_showSecurityMessage", 
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "connectionMgr", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "lobbyContext", 
    "removeOnWgcErrorListener", 
    "servers", 
    "settingsCore", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "skeletons.gui.login_manager.ILoginManager"
  ]
}

### gui.login.Manager.Manager._Manager__dumpUserName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager._Manager__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager._getHost

- Kind: method
- Signature: (self, authMethod, hostName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager._onLoggedOn

- Kind: method
- Signature: (self, responseData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager._onRejected

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager._onWGCInitiated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager._showSecurityMessage

- Kind: method
- Signature: (self, responseData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.addOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.checkWgcCouldRetry

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.clearPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.clearToken2Preference

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.getAvailableSocialNetworks

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.getPreference

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.getWgcPublication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.initiateLogin

- Kind: method
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.initiateRelogin

- Kind: method
- Signature: (self, login, token2, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.initiateSocialLogin

- Kind: method
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.isWgcSteam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.removeOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.servers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.stopWgc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.tryPrepareWGCLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.tryWgcLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.wgcAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.writePeripheryLifetime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.Manager.writePreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Manager"
}

### gui.login.Manager.ONE_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.login.Manager.Preferences

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_Preferences__invalidateSettingsSanity", 
    "_Preferences__readOldPreferencesFormat", 
    "writeLoginInfo"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.login.Manager.Preferences._Preferences__invalidateSettingsSanity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Preferences"
}

### gui.login.Manager.Preferences._Preferences__readOldPreferencesFormat

- Kind: method
- Signature: (self, loginInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Preferences"
}

### gui.login.Manager.Preferences.writeLoginInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Preferences"
}

### gui.login.Manager.SYSTEM_MESSAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_

### gui.login.Manager.SYSTEM_MESSAGES.all

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.SYSTEM_MESSAGES"
}

### gui.login.Manager.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Kind: method
- Signature: (cls, extra, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.SYSTEM_MESSAGES"
}

### gui.login.Manager.SYSTEM_MESSAGES.getWalletStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.SYSTEM_MESSAGES"
}

### gui.login.Manager.SYSTEM_MESSAGES.prebattle_request_name

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.SYSTEM_MESSAGES"
}

### gui.login.Manager.SYSTEM_MESSAGES.unit_errors

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.SYSTEM_MESSAGES"
}

### gui.login.Manager.SYSTEM_MESSAGES.unit_notification

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.SYSTEM_MESSAGES"
}

### gui.login.Manager.SYSTEM_MESSAGES.unit_notification_divisiontype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.SYSTEM_MESSAGES"
}

### gui.login.Manager.SYSTEM_MESSAGES.unit_warnings

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.SYSTEM_MESSAGES"
}

### gui.login.Manager.SYSTEM_MESSAGES.unitbrowser_errors

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.SYSTEM_MESSAGES"
}

### gui.login.Manager.Servers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_Servers__onServerUpdate", 
    "_setServerList", 
    "fini", 
    "onServersStatusChanged", 
    "selectedServer", 
    "selectedServerIdx", 
    "serverList", 
    "setServerPreselection", 
    "startListenCsisQuery", 
    "updateServerList"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.login.Manager.Servers._Servers__onServerUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Servers"
}

### gui.login.Manager.Servers._setServerList

- Kind: method
- Signature: (self, baseServerList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Servers"
}

### gui.login.Manager.Servers.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Servers"
}

### gui.login.Manager.Servers.selectedServer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.Servers"
}

### gui.login.Manager.Servers.selectedServerIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.Servers"
}

### gui.login.Manager.Servers.serverList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Manager.Servers"
}

### gui.login.Manager.Servers.setServerPreselection

- Kind: method
- Signature: (self, peripheryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Servers"
}

### gui.login.Manager.Servers.startListenCsisQuery

- Kind: method
- Signature: (self, startListen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Servers"
}

### gui.login.Manager.Servers.updateServerList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Servers"
}

### gui.login.Manager.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.login.Manager.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.login.Manager.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Waiting"
}

### gui.login.Manager.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Waiting"
}

### gui.login.Manager.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Waiting"
}

### gui.login.Manager.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Waiting"
}

### gui.login.Manager.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Waiting"
}

### gui.login.Manager.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Waiting"
}

### gui.login.Manager.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Waiting"
}

### gui.login.Manager.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Waiting"
}

### gui.login.Manager.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Waiting"
}

### gui.login.Manager.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Waiting"
}

### gui.login.Manager.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Waiting"
}

### gui.login.Manager.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Waiting"
}

### gui.login.Manager.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Waiting"
}

### gui.login.Manager.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Waiting"
}

### gui.login.Manager.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Waiting"
}

### gui.login.Manager.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager.Waiting"
}

### gui.login.Manager._LIMIT_LOGIN_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.login.Manager._PERIPHERY_DEFAULT_LIFETIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.login.Manager._WgcModeManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_WgcModeManager__lobbyContext", 
    "_WgcModeManager__onAccountDone", 
    "_WgcModeManager__onDisconnected", 
    "_WgcModeManager__onRejected", 
    "_WgcModeManager__wgcCheck", 
    "_WgcModeManager__wgcConnect", 
    "checkWgcCouldRetry", 
    "connectionMgr", 
    "destroy", 
    "login", 
    "onLoggedOn", 
    "relogin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.login.Manager._WgcModeManager._WgcModeManager__onAccountDone

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager._WgcModeManager"
}

### gui.login.Manager._WgcModeManager._WgcModeManager__onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager._WgcModeManager"
}

### gui.login.Manager._WgcModeManager._WgcModeManager__onRejected

- Kind: method
- Signature: (self, status, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager._WgcModeManager"
}

### gui.login.Manager._WgcModeManager._WgcModeManager__wgcCheck

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager._WgcModeManager"
}

### gui.login.Manager._WgcModeManager._WgcModeManager__wgcConnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager._WgcModeManager"
}

### gui.login.Manager._WgcModeManager.checkWgcCouldRetry

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager._WgcModeManager"
}

### gui.login.Manager._WgcModeManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager._WgcModeManager"
}

### gui.login.Manager._WgcModeManager.login

- Kind: method
- Signature: (self, selectedServer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager._WgcModeManager"
}

### gui.login.Manager._WgcModeManager.onLoggedOn

- Kind: method
- Signature: (self, responseData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager._WgcModeManager"
}

### gui.login.Manager._WgcModeManager.relogin

- Kind: method
- Signature: (self, token2, selectedServer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Manager._WgcModeManager"
}

### gui.login.Manager._logger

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

### gui.login.Manager._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.login.Manager.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.login.Manager.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.login.Manager.g_preDefinedHosts

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    {
      "name": "onCsisQueryComplete", 
      "type": "Event.Event"
    }, 
    {
      "name": "_hosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__pingRequester", 
      "type": "predefined_hosts._PingRequester"
    }, 
    {
      "name": "_isDataLoaded", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PreDefinedHostList__csisAction", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_urlMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__autoLoginQueryState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onCsisQueryStart", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__recommended", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__csisResponse", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__csisUrl", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_PreDefinedHostList__csisCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_nameMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__lastRoamingHosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_peripheryMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "onPingPerformed", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__availablePeripheriesByRoutingGroup", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__queryCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_PreDefinedHostList__lastCsisUpdateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_isCSISQueryInProgress", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "predefined_hosts._PreDefinedHostList"
}

### gui.login.Manager.makeHtmlString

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

- gui.login.Manager.CONNECTION_METHOD — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login.Manager.DevelopmentServers — DECLARES_METHOD → gui.login.Manager.DevelopmentServers.fini (Runtime class dictionary)
- gui.login.Manager.DevelopmentServers — DECLARES_METHOD → gui.login.Manager.DevelopmentServers.updateServerList (Runtime class dictionary)
- gui.login.Manager.DevelopmentServers — INHERITS → gui.login.Servers.Servers (Runtime class __bases__)
- gui.login.Manager.Event — DECLARES_METHOD → gui.login.Manager.Event.clear (Runtime class dictionary)
- gui.login.Manager.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.login.Manager.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.login.Manager.IConnectionManager — DECLARES_METHOD → gui.login.Manager.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.login.Manager.IConnectionManager — DECLARES_METHOD → gui.login.Manager.IConnectionManager.disconnect (Runtime class dictionary)
- gui.login.Manager.IConnectionManager — DECLARES_METHOD → gui.login.Manager.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.login.Manager.IConnectionManager — DECLARES_METHOD → gui.login.Manager.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.login.Manager.IConnectionManager — DECLARES_METHOD → gui.login.Manager.IConnectionManager.isConnected (Runtime class dictionary)
- gui.login.Manager.IConnectionManager — DECLARES_METHOD → gui.login.Manager.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.login.Manager.IConnectionManager — DECLARES_METHOD → gui.login.Manager.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.login.Manager.IConnectionManager — DECLARES_METHOD → gui.login.Manager.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.login.Manager.IConnectionManager — DECLARES_METHOD → gui.login.Manager.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.login.Manager.IConnectionManager — DECLARES_METHOD → gui.login.Manager.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.login.Manager.IConnectionManager — DECLARES_METHOD → gui.login.Manager.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.login.Manager.IConnectionManager — DECLARES_PROPERTY → gui.login.Manager.IConnectionManager.areaID (Runtime property descriptor)
- gui.login.Manager.IConnectionManager — DECLARES_PROPERTY → gui.login.Manager.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.login.Manager.IConnectionManager — DECLARES_PROPERTY → gui.login.Manager.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.login.Manager.IConnectionManager — DECLARES_PROPERTY → gui.login.Manager.IConnectionManager.databaseID (Runtime property descriptor)
- gui.login.Manager.IConnectionManager — DECLARES_PROPERTY → gui.login.Manager.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.login.Manager.IConnectionManager — DECLARES_PROPERTY → gui.login.Manager.IConnectionManager.loginName (Runtime property descriptor)
- gui.login.Manager.IConnectionManager — DECLARES_PROPERTY → gui.login.Manager.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.login.Manager.IConnectionManager — DECLARES_PROPERTY → gui.login.Manager.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.login.Manager.IConnectionManager — DECLARES_PROPERTY → gui.login.Manager.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.login.Manager.IConnectionManager — DECLARES_PROPERTY → gui.login.Manager.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.login.Manager.IConnectionManager — DECLARES_PROPERTY → gui.login.Manager.IConnectionManager.url (Runtime property descriptor)
- gui.login.Manager.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.clear (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.update (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_METHOD → gui.login.Manager.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.login.Manager.ILobbyContext — DECLARES_PROPERTY → gui.login.Manager.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.login.Manager.ILobbyContext — DECLARES_PROPERTY → gui.login.Manager.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.login.Manager.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login.Manager.ILoginManager — DECLARES_METHOD → gui.login.Manager.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.login.Manager.ILoginManager — DECLARES_METHOD → gui.login.Manager.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.login.Manager.ILoginManager — DECLARES_METHOD → gui.login.Manager.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.login.Manager.ILoginManager — DECLARES_METHOD → gui.login.Manager.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.login.Manager.ILoginManager — DECLARES_METHOD → gui.login.Manager.ILoginManager.fini (Runtime class dictionary)
- gui.login.Manager.ILoginManager — DECLARES_METHOD → gui.login.Manager.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.login.Manager.ILoginManager — DECLARES_METHOD → gui.login.Manager.ILoginManager.getPreference (Runtime class dictionary)
- gui.login.Manager.ILoginManager — DECLARES_METHOD → gui.login.Manager.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.login.Manager.ILoginManager — DECLARES_METHOD → gui.login.Manager.ILoginManager.init (Runtime class dictionary)
- gui.login.Manager.ILoginManager — DECLARES_METHOD → gui.login.Manager.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.login.Manager.ILoginManager — DECLARES_METHOD → gui.login.Manager.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.login.Manager.ILoginManager — DECLARES_METHOD → gui.login.Manager.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.login.Manager.ILoginManager — DECLARES_METHOD → gui.login.Manager.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.login.Manager.ILoginManager — DECLARES_METHOD → gui.login.Manager.ILoginManager.stopWgc (Runtime class dictionary)
- gui.login.Manager.ILoginManager — DECLARES_METHOD → gui.login.Manager.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.login.Manager.ILoginManager — DECLARES_METHOD → gui.login.Manager.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.login.Manager.ILoginManager — DECLARES_METHOD → gui.login.Manager.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.login.Manager.ILoginManager — DECLARES_METHOD → gui.login.Manager.ILoginManager.writePreferences (Runtime class dictionary)
- gui.login.Manager.ILoginManager — DECLARES_PROPERTY → gui.login.Manager.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.login.Manager.ILoginManager — DECLARES_PROPERTY → gui.login.Manager.ILoginManager.servers (Runtime property descriptor)
- gui.login.Manager.ILoginManager — DECLARES_PROPERTY → gui.login.Manager.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.login.Manager.ILoginManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login.Manager.ISettingsCore — DECLARES_METHOD → gui.login.Manager.ISettingsCore.applySetting (Runtime class dictionary)
- gui.login.Manager.ISettingsCore — DECLARES_METHOD → gui.login.Manager.ISettingsCore.applySettings (Runtime class dictionary)
- gui.login.Manager.ISettingsCore — DECLARES_METHOD → gui.login.Manager.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.login.Manager.ISettingsCore — DECLARES_METHOD → gui.login.Manager.ISettingsCore.clear (Runtime class dictionary)
- gui.login.Manager.ISettingsCore — DECLARES_METHOD → gui.login.Manager.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.login.Manager.ISettingsCore — DECLARES_METHOD → gui.login.Manager.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.login.Manager.ISettingsCore — DECLARES_METHOD → gui.login.Manager.ISettingsCore.fini (Runtime class dictionary)
- gui.login.Manager.ISettingsCore — DECLARES_METHOD → gui.login.Manager.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.login.Manager.ISettingsCore — DECLARES_METHOD → gui.login.Manager.ISettingsCore.getSetting (Runtime class dictionary)
- gui.login.Manager.ISettingsCore — DECLARES_METHOD → gui.login.Manager.ISettingsCore.init (Runtime class dictionary)
- gui.login.Manager.ISettingsCore — DECLARES_METHOD → gui.login.Manager.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.login.Manager.ISettingsCore — DECLARES_METHOD → gui.login.Manager.ISettingsCore.packSettings (Runtime class dictionary)
- gui.login.Manager.ISettingsCore — DECLARES_METHOD → gui.login.Manager.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.login.Manager.ISettingsCore — DECLARES_METHOD → gui.login.Manager.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.login.Manager.ISettingsCore — DECLARES_METHOD → gui.login.Manager.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.login.Manager.ISettingsCore — DECLARES_METHOD → gui.login.Manager.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.login.Manager.ISettingsCore — DECLARES_PROPERTY → gui.login.Manager.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.login.Manager.ISettingsCore — DECLARES_PROPERTY → gui.login.Manager.ISettingsCore.isReady (Runtime property descriptor)
- gui.login.Manager.ISettingsCore — DECLARES_PROPERTY → gui.login.Manager.ISettingsCore.options (Runtime property descriptor)
- gui.login.Manager.ISettingsCore — DECLARES_PROPERTY → gui.login.Manager.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.login.Manager.ISettingsCore — DECLARES_PROPERTY → gui.login.Manager.ISettingsCore.storages (Runtime property descriptor)
- gui.login.Manager.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login.Manager.LOGIN_STATUS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager._Manager__dumpUserName (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager._Manager__onServerSettingsChanged (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager._getHost (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager._onLoggedOn (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager._onRejected (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager._onWGCInitiated (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager._showSecurityMessage (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager.addOnWgcErrorListener (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager.checkWgcCouldRetry (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager.clearPreferences (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager.clearToken2Preference (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager.fini (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager.getPreference (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager.getWgcPublication (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager.init (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager.initiateLogin (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager.initiateRelogin (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager.initiateSocialLogin (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager.stopWgc (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager.tryWgcLogin (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager.writePeripheryLifetime (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_METHOD → gui.login.Manager.Manager.writePreferences (Runtime class dictionary)
- gui.login.Manager.Manager — DECLARES_PROPERTY → gui.login.Manager.Manager.isWgcSteam (Runtime property descriptor)
- gui.login.Manager.Manager — DECLARES_PROPERTY → gui.login.Manager.Manager.servers (Runtime property descriptor)
- gui.login.Manager.Manager — DECLARES_PROPERTY → gui.login.Manager.Manager.wgcAvailable (Runtime property descriptor)
- gui.login.Manager.Manager — INHERITS → skeletons.gui.login_manager.ILoginManager (Runtime class __bases__)
- gui.login.Manager.Preferences — DECLARES_METHOD → gui.login.Manager.Preferences._Preferences__invalidateSettingsSanity (Runtime class dictionary)
- gui.login.Manager.Preferences — DECLARES_METHOD → gui.login.Manager.Preferences._Preferences__readOldPreferencesFormat (Runtime class dictionary)
- gui.login.Manager.Preferences — DECLARES_METHOD → gui.login.Manager.Preferences.writeLoginInfo (Runtime class dictionary)
- gui.login.Manager.Preferences — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.login.Manager.SYSTEM_MESSAGES — DECLARES_METHOD → gui.login.Manager.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.login.Manager.SYSTEM_MESSAGES — DECLARES_METHOD → gui.login.Manager.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.login.Manager.SYSTEM_MESSAGES — DECLARES_METHOD → gui.login.Manager.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.login.Manager.SYSTEM_MESSAGES — DECLARES_METHOD → gui.login.Manager.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.login.Manager.SYSTEM_MESSAGES — DECLARES_METHOD → gui.login.Manager.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.login.Manager.SYSTEM_MESSAGES — DECLARES_METHOD → gui.login.Manager.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.login.Manager.SYSTEM_MESSAGES — DECLARES_METHOD → gui.login.Manager.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.login.Manager.SYSTEM_MESSAGES — DECLARES_METHOD → gui.login.Manager.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.login.Manager.SYSTEM_MESSAGES — DECLARES_METHOD → gui.login.Manager.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.login.Manager.SYSTEM_MESSAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login.Manager.Servers — DECLARES_METHOD → gui.login.Manager.Servers._Servers__onServerUpdate (Runtime class dictionary)
- gui.login.Manager.Servers — DECLARES_METHOD → gui.login.Manager.Servers._setServerList (Runtime class dictionary)
- gui.login.Manager.Servers — DECLARES_METHOD → gui.login.Manager.Servers.fini (Runtime class dictionary)
- gui.login.Manager.Servers — DECLARES_METHOD → gui.login.Manager.Servers.setServerPreselection (Runtime class dictionary)
- gui.login.Manager.Servers — DECLARES_METHOD → gui.login.Manager.Servers.startListenCsisQuery (Runtime class dictionary)
- gui.login.Manager.Servers — DECLARES_METHOD → gui.login.Manager.Servers.updateServerList (Runtime class dictionary)
- gui.login.Manager.Servers — DECLARES_PROPERTY → gui.login.Manager.Servers.selectedServer (Runtime property descriptor)
- gui.login.Manager.Servers — DECLARES_PROPERTY → gui.login.Manager.Servers.selectedServerIdx (Runtime property descriptor)
- gui.login.Manager.Servers — DECLARES_PROPERTY → gui.login.Manager.Servers.serverList (Runtime property descriptor)
- gui.login.Manager.Servers — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login.Manager.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.login.Manager.Waiting — DECLARES_METHOD → gui.login.Manager.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.login.Manager.Waiting — DECLARES_METHOD → gui.login.Manager.Waiting.cancelCallback (Runtime class dictionary)
- gui.login.Manager.Waiting — DECLARES_METHOD → gui.login.Manager.Waiting.close (Runtime class dictionary)
- gui.login.Manager.Waiting — DECLARES_METHOD → gui.login.Manager.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.login.Manager.Waiting — DECLARES_METHOD → gui.login.Manager.Waiting.getWaiting (Runtime class dictionary)
- gui.login.Manager.Waiting — DECLARES_METHOD → gui.login.Manager.Waiting.getWaitingView (Runtime class dictionary)
- gui.login.Manager.Waiting — DECLARES_METHOD → gui.login.Manager.Waiting.hide (Runtime class dictionary)
- gui.login.Manager.Waiting — DECLARES_METHOD → gui.login.Manager.Waiting.isOpened (Runtime class dictionary)
- gui.login.Manager.Waiting — DECLARES_METHOD → gui.login.Manager.Waiting.isResumeLocked (Runtime class dictionary)
- gui.login.Manager.Waiting — DECLARES_METHOD → gui.login.Manager.Waiting.isSuspended (Runtime class dictionary)
- gui.login.Manager.Waiting — DECLARES_METHOD → gui.login.Manager.Waiting.isVisible (Runtime class dictionary)
- gui.login.Manager.Waiting — DECLARES_METHOD → gui.login.Manager.Waiting.resume (Runtime class dictionary)
- gui.login.Manager.Waiting — DECLARES_METHOD → gui.login.Manager.Waiting.rollback (Runtime class dictionary)
- gui.login.Manager.Waiting — DECLARES_METHOD → gui.login.Manager.Waiting.show (Runtime class dictionary)
- gui.login.Manager.Waiting — DECLARES_METHOD → gui.login.Manager.Waiting.snapshort (Runtime class dictionary)
- gui.login.Manager.Waiting — DECLARES_METHOD → gui.login.Manager.Waiting.suspend (Runtime class dictionary)
- gui.login.Manager.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login.Manager._WgcModeManager — DECLARES_METHOD → gui.login.Manager._WgcModeManager._WgcModeManager__onAccountDone (Runtime class dictionary)
- gui.login.Manager._WgcModeManager — DECLARES_METHOD → gui.login.Manager._WgcModeManager._WgcModeManager__onDisconnected (Runtime class dictionary)
- gui.login.Manager._WgcModeManager — DECLARES_METHOD → gui.login.Manager._WgcModeManager._WgcModeManager__onRejected (Runtime class dictionary)
- gui.login.Manager._WgcModeManager — DECLARES_METHOD → gui.login.Manager._WgcModeManager._WgcModeManager__wgcCheck (Runtime class dictionary)
- gui.login.Manager._WgcModeManager — DECLARES_METHOD → gui.login.Manager._WgcModeManager._WgcModeManager__wgcConnect (Runtime class dictionary)
- gui.login.Manager._WgcModeManager — DECLARES_METHOD → gui.login.Manager._WgcModeManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.login.Manager._WgcModeManager — DECLARES_METHOD → gui.login.Manager._WgcModeManager.destroy (Runtime class dictionary)
- gui.login.Manager._WgcModeManager — DECLARES_METHOD → gui.login.Manager._WgcModeManager.login (Runtime class dictionary)
- gui.login.Manager._WgcModeManager — DECLARES_METHOD → gui.login.Manager._WgcModeManager.onLoggedOn (Runtime class dictionary)
- gui.login.Manager._WgcModeManager — DECLARES_METHOD → gui.login.Manager._WgcModeManager.relogin (Runtime class dictionary)
- gui.login.Manager._WgcModeManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login.Manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.login.Manager — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.login.Manager — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.login.Manager — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.login.Manager — EXPOSES_RUNTIME_INSTANCE → predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.login.Manager — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.login.Manager — IMPORTS → Settings (Runtime module namespace reference)
- gui.login.Manager — IMPORTS → WGC (Runtime module namespace reference)
- gui.login.Manager — IMPORTS → constants (Runtime module namespace reference)
- gui.login.Manager — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.login.Manager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.login.Manager — IMPORTS → logging (Runtime module namespace reference)
- gui.login.Manager — IMPORTS → pickle (Runtime module namespace reference)
- gui.login.Manager — IMPORTS → time (Runtime module namespace reference)
- gui.login.Manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:22Z | runtime_introspection | Read-only REPL inventory: 205 symbols and 206 relationships.
