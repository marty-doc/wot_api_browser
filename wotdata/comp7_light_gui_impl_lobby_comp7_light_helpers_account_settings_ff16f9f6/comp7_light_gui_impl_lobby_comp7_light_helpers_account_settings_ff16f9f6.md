# comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings runtime API

- Module: comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:43Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AccountSettings", 
    "COMP7_LIGHT_UI_SECTION", 
    "COMP7_LIGHT_UMG_ENTRY_POINT_SEEN", 
    "COMP7_LIGHT_UMG_PROGRESSION_POINTS_SEEN", 
    "COMP7_LIGHT_UMG_SEEN_QUESTS", 
    "absolute_import", 
    "getLastSeenQuestData", 
    "getPrevUmgProgressionPointsSeen", 
    "getUmgEntryPointSeen", 
    "markUmgEntryPointSeen", 
    "setLastSeenQuestData", 
    "setUmgProgressionPointsSeen"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings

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

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.COMP7_LIGHT_UI_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.COMP7_LIGHT_UMG_ENTRY_POINT_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.COMP7_LIGHT_UMG_PROGRESSION_POINTS_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.COMP7_LIGHT_UMG_SEEN_QUESTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.getLastSeenQuestData

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.getPrevUmgProgressionPointsSeen

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.getUmgEntryPointSeen

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.markUmgEntryPointSeen

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.setLastSeenQuestData

- Kind: function
- Signature: (questID, questData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.setUmgProgressionPointsSeen

- Kind: function
- Signature: (curPoints)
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

- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings._getValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings._readSection (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings._readUserSection (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings._setValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.clearCache (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.convert (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getCounters (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getFavorites (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getFilter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getManualData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getNotifications (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.rebindKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setCounters (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setFavorites (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setFilter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setManualData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setNotifications (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.account_settings.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:43Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 56 relationships.
