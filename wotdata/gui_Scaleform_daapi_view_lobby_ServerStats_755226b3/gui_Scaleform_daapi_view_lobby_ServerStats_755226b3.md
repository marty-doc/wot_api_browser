# gui.Scaleform.daapi.view.lobby.ServerStats runtime API

- Module: gui.Scaleform.daapi.view.lobby.ServerStats
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:43Z
- Symbols: 117
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.ServerStats

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BigWorld", 
    "DialogFlags", 
    "EVENT_BUS_SCOPE", 
    "GUI_SETTINGS", 
    "HOST_AVAILABILITY", 
    "IConnectionManager", 
    "ILegacyListener", 
    "IReloginController", 
    "IServerStatsController", 
    "ISettingsCore", 
    "R", 
    "REQUEST_RATE", 
    "ResSimpleDialogBuilder", 
    "ServerStats", 
    "ServerStatsMeta", 
    "ServersDataProvider", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "events", 
    "g_preDefinedHosts", 
    "i18n", 
    "logging", 
    "makeTooltip", 
    "showSimple", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.Scaleform.daapi.view.lobby.ServerStats.DialogFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "TOP_FULLSCREEN_WINDOW", 
    "TOP_WINDOW", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.ServerStats.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.ServerStats.GUI_SETTINGS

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

### gui.Scaleform.daapi.view.lobby.ServerStats.HOST_AVAILABILITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IGNORED", 
    "NOT_AVAILABLE", 
    "NOT_RECOMMENDED", 
    "RECOMMENDED", 
    "REQUESTED", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager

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

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "onPlayerAdded", 
    "onPlayerRemoved", 
    "onPlayerRosterChanged", 
    "onPlayerStateChanged", 
    "onPlayerTeamNumberChanged", 
    "onPropertyUpdated", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPlayerAdded

- Kind: method
- Signature: (self, entity, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPlayerRemoved

- Kind: method
- Signature: (self, entity, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPlayerRosterChanged

- Kind: method
- Signature: (self, entity, actorInfo, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPlayerStateChanged

- Kind: method
- Signature: (self, entity, roster, accountInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPlayerTeamNumberChanged

- Kind: method
- Signature: (self, entity, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPropertyUpdated

- Kind: method
- Signature: (self, entity, propertyName, propertyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onRostersChanged

- Kind: method
- Signature: (self, entity, rosters, full)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onSettingUpdated

- Kind: method
- Signature: (self, entity, settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onTeamStatesReceived

- Kind: method
- Signature: (self, entity, team1State, team2State)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IReloginController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "doRelogin", 
    "isActive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IReloginController.doRelogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IReloginController"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IReloginController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IReloginController"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IServerStatsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormattedStats", 
    "getStats", 
    "onStatsReceived"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IServerStatsController.getFormattedStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IServerStatsController"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IServerStatsController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IServerStatsController"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore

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

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.REQUEST_RATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALWAYS", 
    "NEVER", 
    "ON_REQUEST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ResSimpleDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "setMessagesAndButtons"
  ], 
  "bases": [
    "gui.impl.dialogs.builders.SimpleDialogBuilder"
  ]
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ResSimpleDialogBuilder.setMessagesAndButtons

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ResSimpleDialogBuilder"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_ServerStats__onRelogin", 
    "_ServerStats__onServersUpdate", 
    "_ServerStats__onStatsReceived", 
    "_dispose", 
    "_populate", 
    "_settingsCore", 
    "_updateCurrentServerInfo", 
    "_updateRoamingCtrl", 
    "_updateServersList", 
    "connectionMgr", 
    "relogin", 
    "reloginCtrl", 
    "serverStats", 
    "startListenCsisUpdate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ServerStatsMeta.ServerStatsMeta", 
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._ServerStats__onRelogin

- Kind: method
- Signature: (self, isCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._ServerStats__onServersUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._ServerStats__onStatsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._updateCurrentServerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._updateRoamingCtrl

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._updateServersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats.relogin

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats.startListenCsisUpdate

- Kind: method
- Signature: (self, startListenCsis)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "as_changePeripheryFailedS", 
    "as_disableRoamingDDS", 
    "as_getServersDPS", 
    "as_setSelectedServerIndexS", 
    "as_setServerStatsInfoS", 
    "as_setServerStatsS", 
    "relogin", 
    "startListenCsisUpdate"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_changePeripheryFailedS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_disableRoamingDDS

- Kind: method
- Signature: (self, disable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_getServersDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_setSelectedServerIndexS

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_setServerStatsInfoS

- Kind: method
- Signature: (self, tooltipFullData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_setServerStatsS

- Kind: method
- Signature: (self, stats, tooltipType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.relogin

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.startListenCsisUpdate

- Kind: method
- Signature: (self, startListenCsis)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_ServersDataProvider__PING_MAX_VALUE", 
    "_ServersDataProvider__checkPingForValidStatus", 
    "_ServersDataProvider__clearLists", 
    "_ServersDataProvider__connectionManager", 
    "_ServersDataProvider__getUpdatedPingStatus", 
    "_ServersDataProvider__onSettingsChanged", 
    "_ServersDataProvider__settingsCore", 
    "_makeVO", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "getSelectedID", 
    "getSelectedIdx", 
    "getVO", 
    "isColorBlind", 
    "pyGetSelectedIdx", 
    "rebuildList", 
    "refreshRandomItems", 
    "refreshSingleItem", 
    "requestItemAtHandler", 
    "resetSelectedIndex", 
    "setSelectedID"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider._ServersDataProvider__checkPingForValidStatus

- Kind: method
- Signature: (incomeStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider._ServersDataProvider__clearLists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider._ServersDataProvider__getUpdatedPingStatus

- Kind: method
- Signature: (self, pingStatus, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider._ServersDataProvider__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider._makeVO

- Kind: method
- Signature: (self, index, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.buildList

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.getSelectedID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.getSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.getVO

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.isColorBlind

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.rebuildList

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.refreshRandomItems

- Kind: method
- Signature: (self, indexes, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.refreshSingleItem

- Kind: method
- Signature: (self, index, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.requestItemAtHandler

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.resetSelectedIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.setSelectedID

- Kind: method
- Signature: (self, sid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats._logger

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

### gui.Scaleform.daapi.view.lobby.ServerStats.g_preDefinedHosts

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

### gui.Scaleform.daapi.view.lobby.ServerStats.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.ServerStats.showSimple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.ServerStats.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.ServerStats.wg_await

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

- gui.Scaleform.daapi.view.lobby.ServerStats.DialogFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.HOST_AVAILABILITY — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPlayerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPlayerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPlayerRosterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPropertyUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onRostersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onSettingUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onTeamStatesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.IReloginController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.IReloginController.doRelogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IReloginController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.ServerStats.IReloginController.isActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IReloginController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.IServerStatsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.IServerStatsController.getFormattedStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IServerStatsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.IServerStatsController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IServerStatsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.REQUEST_RATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.ResSimpleDialogBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ResSimpleDialogBuilder.setMessagesAndButtons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ResSimpleDialogBuilder — INHERITS → gui.impl.dialogs.builders.SimpleDialogBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_changePeripheryFailedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_disableRoamingDDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_getServersDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_setSelectedServerIndexS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_setServerStatsInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_setServerStatsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.relogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.startListenCsisUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._ServerStats__onRelogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._ServerStats__onServersUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._ServerStats__onStatsReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._updateCurrentServerInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._updateRoamingCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._updateServersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats.relogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats.startListenCsisUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats — INHERITS → gui.Scaleform.daapi.view.meta.ServerStatsMeta.ServerStatsMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider._ServersDataProvider__checkPingForValidStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider._ServersDataProvider__clearLists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider._ServersDataProvider__getUpdatedPingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider._ServersDataProvider__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.getSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.getSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.rebuildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.refreshRandomItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.refreshSingleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.requestItemAtHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.resetSelectedIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.setSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.isColorBlind (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.ServerStats — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.ServerStats — EXPOSES_RUNTIME_INSTANCE → predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.ServerStats — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.ServerStats — IMPORTS → constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.ServerStats — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.ServerStats — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.ServerStats — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.ServerStats — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:43Z | runtime_introspection | Read-only REPL inventory: 117 symbols and 119 relationships.
