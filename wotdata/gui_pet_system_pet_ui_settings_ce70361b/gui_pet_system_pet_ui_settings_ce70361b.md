# gui.pet_system.pet_ui_settings runtime API

- Module: gui.pet_system.pet_ui_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:34Z
- Symbols: 71
- Resources: 0

## Runtime symbols

### gui.pet_system.pet_ui_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountSettings", 
    "EVENT_BUS_SCOPE", 
    "PetSystem", 
    "PetUISettings", 
    "deepcopy", 
    "events_constants", 
    "g_eventBus", 
    "typing"
  ]
}

### gui.pet_system.pet_ui_settings.AccountSettings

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

### gui.pet_system.pet_ui_settings.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.AccountSettings"
}

### gui.pet_system.pet_ui_settings.EVENT_BUS_SCOPE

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

### gui.pet_system.pet_ui_settings.PetSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "SEEN_IN_STORAGE_PET_IDS", 
    "SEEN_PET_LEVELS", 
    "SEEN_PET_NAME_IDS", 
    "SEEN_PROMO_PET_IDS", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.pet_ui_settings.PetUISettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_getSetting", 
    "_setSetting", 
    "addSeenPromoPetID", 
    "getLastSeenSynergyLevel", 
    "getSeenInStoragePetIDs", 
    "getSeenPetNameIDs", 
    "getSeenPromoPetIDs", 
    "setLastSeenSynergyLevel", 
    "setSeenInStoragePetIDs", 
    "setSeenPetNameIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.pet_ui_settings.PetUISettings._getSetting

- Kind: method
- Signature: (cls, settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.PetUISettings"
}

### gui.pet_system.pet_ui_settings.PetUISettings._setSetting

- Kind: method
- Signature: (cls, settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.PetUISettings"
}

### gui.pet_system.pet_ui_settings.PetUISettings.addSeenPromoPetID

- Kind: method
- Signature: (cls, seenPetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.PetUISettings"
}

### gui.pet_system.pet_ui_settings.PetUISettings.getLastSeenSynergyLevel

- Kind: method
- Signature: (cls, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.PetUISettings"
}

### gui.pet_system.pet_ui_settings.PetUISettings.getSeenInStoragePetIDs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.PetUISettings"
}

### gui.pet_system.pet_ui_settings.PetUISettings.getSeenPetNameIDs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.PetUISettings"
}

### gui.pet_system.pet_ui_settings.PetUISettings.getSeenPromoPetIDs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.PetUISettings"
}

### gui.pet_system.pet_ui_settings.PetUISettings.setLastSeenSynergyLevel

- Kind: method
- Signature: (cls, petID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.PetUISettings"
}

### gui.pet_system.pet_ui_settings.PetUISettings.setSeenInStoragePetIDs

- Kind: method
- Signature: (cls, seenPetIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.PetUISettings"
}

### gui.pet_system.pet_ui_settings.PetUISettings.setSeenPetNameIDs

- Kind: method
- Signature: (cls, seenPetNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_ui_settings.PetUISettings"
}

### gui.pet_system.pet_ui_settings.deepcopy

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

- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings._getValue (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings._readSection (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings._readUserSection (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings._setValue (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.clearCache (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.convert (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.getCounters (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.getFavorites (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.getFilter (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.getManualData (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.getNotifications (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.getSettings (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.rebindKey (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.setCounters (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.setFavorites (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.setFilter (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.setManualData (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.setNotifications (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.setSettings (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_ui_settings.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_ui_settings.PetSystem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_ui_settings.PetUISettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.PetUISettings._getSetting (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.PetUISettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.PetUISettings._setSetting (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.PetUISettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.PetUISettings.addSeenPromoPetID (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.PetUISettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.PetUISettings.getLastSeenSynergyLevel (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.PetUISettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.PetUISettings.getSeenInStoragePetIDs (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.PetUISettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.PetUISettings.getSeenPetNameIDs (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.PetUISettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.PetUISettings.getSeenPromoPetIDs (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.PetUISettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.PetUISettings.setLastSeenSynergyLevel (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.PetUISettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.PetUISettings.setSeenInStoragePetIDs (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.PetUISettings — DECLARES_METHOD → gui.pet_system.pet_ui_settings.PetUISettings.setSeenPetNameIDs (Runtime class dictionary)
- gui.pet_system.pet_ui_settings.PetUISettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_ui_settings — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.pet_system.pet_ui_settings — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:34Z | runtime_introspection | Read-only REPL inventory: 71 symbols and 71 relationships.
