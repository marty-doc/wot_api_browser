# gui.impl.lobby.crew.filter.state runtime API

- Module: gui.impl.lobby.crew.filter.state
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:39Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.filter.state

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountSettings", 
    "Event", 
    "FilterState", 
    "Iterable", 
    "Persistor", 
    "TANKMEN_LIST", 
    "ToggleGroupType", 
    "defaultdict"
  ]
}

### gui.impl.lobby.crew.filter.state.AccountSettings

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

### gui.impl.lobby.crew.filter.state.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

### gui.impl.lobby.crew.filter.state.Event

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

### gui.impl.lobby.crew.filter.state.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.Event"
}

### gui.impl.lobby.crew.filter.state.FilterState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "GROUPS", 
    "_clear", 
    "_reinitState", 
    "clear", 
    "reinit", 
    "searchString", 
    "state", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.filter.state.FilterState._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.FilterState"
}

### gui.impl.lobby.crew.filter.state.FilterState._reinitState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.FilterState"
}

### gui.impl.lobby.crew.filter.state.FilterState.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.FilterState"
}

### gui.impl.lobby.crew.filter.state.FilterState.reinit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.FilterState"
}

### gui.impl.lobby.crew.filter.state.FilterState.searchString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.filter.state.FilterState"
}

### gui.impl.lobby.crew.filter.state.FilterState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.state.FilterState"
}

### gui.impl.lobby.crew.filter.state.FilterState.update

- Kind: method
- Signature: (self, groupID, fieldID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.FilterState"
}

### gui.impl.lobby.crew.filter.state.Iterable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.filter.state.Persistor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_Persistor__storableState", 
    "load", 
    "save"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.filter.state.Persistor._Persistor__storableState

- Kind: method
- Signature: (self, stateDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.Persistor"
}

### gui.impl.lobby.crew.filter.state.Persistor.load

- Kind: method
- Signature: (self, stateDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.Persistor"
}

### gui.impl.lobby.crew.filter.state.Persistor.save

- Kind: method
- Signature: (self, stateDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.state.Persistor"
}

### gui.impl.lobby.crew.filter.state.TANKMEN_LIST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.filter.state.ToggleGroupType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "DEFAULT", 
    "LOCATION", 
    "NATION", 
    "PERSONALDATATYPE", 
    "TANKMANKIND", 
    "TANKMANROLE", 
    "VEHICLECD", 
    "VEHICLEGRADE", 
    "VEHICLETIER", 
    "VEHICLETYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.filter.state.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.state.Event — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.Event.clear (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.crew.filter.state.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.FilterState._clear (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.FilterState._reinitState (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.FilterState.clear (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.FilterState.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.FilterState.update (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.FilterState — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.state.FilterState.searchString (Runtime property descriptor)
- gui.impl.lobby.crew.filter.state.FilterState — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.state.FilterState.state (Runtime property descriptor)
- gui.impl.lobby.crew.filter.state.FilterState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.state.Iterable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.state.Persistor — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.Persistor._Persistor__storableState (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.Persistor — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.Persistor.load (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.Persistor — DECLARES_METHOD → gui.impl.lobby.crew.filter.state.Persistor.save (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.Persistor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.state.ToggleGroupType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.filter.state.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:56:44Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 73 relationships.
