# gui.battle_control.controllers.battle_hints.history runtime API

- Module: gui.battle_control.controllers.battle_hints.history
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:03Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.battle_hints.history

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AccountSettings", 
    "BattleHintsHistory", 
    "BattleReplay", 
    "LOG_WARNING", 
    "_PREFS_NAME", 
    "_createEmptyHistory", 
    "_logger", 
    "absolute_import", 
    "condition", 
    "g_playerEvents", 
    "getLogger", 
    "time", 
    "typing"
  ]
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings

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

### gui.battle_control.controllers.battle_hints.history.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.AccountSettings"
}

### gui.battle_control.controllers.battle_hints.history.BattleHintsHistory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_enabled", 
    "_history", 
    "_load", 
    "_update", 
    "destroy", 
    "getLastDisplayTime", 
    "getPerBattleCount", 
    "getTotalDisplayCount", 
    "ifEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.battle_hints.history.BattleHintsHistory._load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.BattleHintsHistory"
}

### gui.battle_control.controllers.battle_hints.history.BattleHintsHistory._update

- Kind: method
- Signature: (self, battleHint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.BattleHintsHistory"
}

### gui.battle_control.controllers.battle_hints.history.BattleHintsHistory.destroy

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.BattleHintsHistory"
}

### gui.battle_control.controllers.battle_hints.history.BattleHintsHistory.getLastDisplayTime

- Kind: method
- Signature: (self, uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.BattleHintsHistory"
}

### gui.battle_control.controllers.battle_hints.history.BattleHintsHistory.getPerBattleCount

- Kind: method
- Signature: (self, uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.BattleHintsHistory"
}

### gui.battle_control.controllers.battle_hints.history.BattleHintsHistory.getTotalDisplayCount

- Kind: method
- Signature: (self, uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.BattleHintsHistory"
}

### gui.battle_control.controllers.battle_hints.history.BattleHintsHistory.ifEnabled

- Kind: method
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.history.BattleHintsHistory"
}

### gui.battle_control.controllers.battle_hints.history.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.battle_hints.history._PREFS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.battle_hints.history._createEmptyHistory

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.battle_hints.history._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.battle_control.controllers.battle_hints.history.condition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.battle_hints.history.g_playerEvents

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

### gui.battle_control.controllers.battle_hints.history.getLogger

- Kind: function
- Signature: (*names)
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

- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings._getValue (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings._readSection (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings._readUserSection (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings._setValue (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.clearCache (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.convert (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.getCounters (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.getFavorites (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.getFilter (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.getManualData (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.getNotifications (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.getSettings (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.rebindKey (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.setCounters (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.setFavorites (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.setFilter (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.setManualData (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.setNotifications (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.setSettings (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.history.BattleHintsHistory — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.BattleHintsHistory._load (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.BattleHintsHistory — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.BattleHintsHistory._update (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.BattleHintsHistory — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.BattleHintsHistory.destroy (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.BattleHintsHistory — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.BattleHintsHistory.getLastDisplayTime (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.BattleHintsHistory — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.BattleHintsHistory.getPerBattleCount (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.BattleHintsHistory — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.BattleHintsHistory.getTotalDisplayCount (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.BattleHintsHistory — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.history.BattleHintsHistory.ifEnabled (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.history.BattleHintsHistory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.history — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.battle_hints.history — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.battle_control.controllers.battle_hints.history — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.battle_hints.history — IMPORTS → time (Runtime module namespace reference)
- gui.battle_control.controllers.battle_hints.history — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:03Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 69 relationships.
