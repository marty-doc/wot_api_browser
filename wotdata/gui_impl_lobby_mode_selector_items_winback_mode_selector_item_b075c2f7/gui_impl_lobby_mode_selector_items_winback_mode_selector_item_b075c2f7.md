# gui.impl.lobby.mode_selector.items.winback_mode_selector_item runtime API

- Module: gui.impl.lobby.mode_selector.items.winback_mode_selector_item
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:23Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AccountSettings", 
    "ModeSelectorPopoverEvent", 
    "PREBATTLE_ACTION_NAME", 
    "R", 
    "RandomModeSelectorItem", 
    "Winback", 
    "WinbackModeSelectorItem", 
    "battle_selector_items", 
    "g_eventBus", 
    "getWinbackSetting", 
    "replaceNoneKwargsModel"
  ]
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings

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

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.ModeSelectorPopoverEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "NAME"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_CARD_VISUAL_TYPE", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onInitializing", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.Winback

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_SELECTOR_SETTINGS_BULLET_SHOWN", 
    "COMPLETED_STARTING_QUEST_COUNT", 
    "INTRO_SHOWN", 
    "WINBACK_SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_WinbackModeSelectorItem__fillCardModel", 
    "_WinbackModeSelectorItem__onAccountSettingsChanging", 
    "_WinbackModeSelectorItem__onModeSelectorPopoverEvent", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isInfoIconVisible", 
    "_onDisposing", 
    "_onInitializing", 
    "getViewModel", 
    "isSelected", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.random_mode_selector_item.RandomModeSelectorItem"
  ]
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._WinbackModeSelectorItem__fillCardModel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._WinbackModeSelectorItem__onAccountSettingsChanging

- Kind: method
- Signature: (self, key, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._WinbackModeSelectorItem__onModeSelectorPopoverEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._isInfoIconVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._onDisposing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem.isSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem.modeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem"
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.getWinbackSetting

- Kind: function
- Signature: (settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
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

- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.ModeSelectorPopoverEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._WinbackModeSelectorItem__fillCardModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._WinbackModeSelectorItem__onAccountSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._WinbackModeSelectorItem__onModeSelectorPopoverEvent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._isInfoIconVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem.getViewModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem.isSelected (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem.modeName (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.random_mode_selector_item.RandomModeSelectorItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.Winback — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item — IMPORTS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:00:36Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 73 relationships.
