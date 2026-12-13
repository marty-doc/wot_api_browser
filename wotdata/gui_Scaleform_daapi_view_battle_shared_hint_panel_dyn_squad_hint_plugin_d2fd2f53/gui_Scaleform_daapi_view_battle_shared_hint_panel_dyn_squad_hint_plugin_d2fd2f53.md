# gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:20Z
- Symbols: 155
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "ARENA_PERIOD", 
    "AccountSettings", 
    "CallbackDelayer", 
    "CommandMapping", 
    "DYN_SQUAD_HINT_SECTION", 
    "DynSquadHintPlugin", 
    "EVENT_BUS_SCOPE", 
    "GameEvent", 
    "HintData", 
    "HintPanelPlugin", 
    "HintPriority", 
    "IBattleSessionProvider", 
    "R", 
    "TYPE_CHECKING", 
    "VEHICLE_VIEW_STATE", 
    "VOIP", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_eventBus", 
    "getReadableKey", 
    "getVirtualKey", 
    "logging"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DYN_SQUAD_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_DynSquadHintPlugin__addHint", 
    "_DynSquadHintPlugin__areOtherIndicatorsShown", 
    "_DynSquadHintPlugin__canShowHint", 
    "_DynSquadHintPlugin__onDynSquadCreatedOrJoined", 
    "_DynSquadHintPlugin__onHintTimeOut", 
    "_DynSquadHintPlugin__onToggleVoipChannel", 
    "_DynSquadHintPlugin__onVehicleStateUpdated", 
    "_DynSquadHintPlugin__removeHint", 
    "_DynSquadHintPlugin__updateHint", 
    "_HINT_BATTLES_COOLDOWN", 
    "_HINT_DAY_COOLDOWN", 
    "_HINT_TIMEOUT", 
    "_getHint", 
    "hide", 
    "isSuitable", 
    "sessionProvider", 
    "setPeriod", 
    "show", 
    "start", 
    "stop", 
    "updateMapping"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin._DynSquadHintPlugin__addHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin._DynSquadHintPlugin__areOtherIndicatorsShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin._DynSquadHintPlugin__canShowHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin._DynSquadHintPlugin__onDynSquadCreatedOrJoined

- Kind: method
- Signature: (self, isCreator, squadID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin._DynSquadHintPlugin__onHintTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin._DynSquadHintPlugin__onToggleVoipChannel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin._DynSquadHintPlugin__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin._DynSquadHintPlugin__removeHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin._DynSquadHintPlugin__updateHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin.updateMapping

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.GameEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

HintData(vKey, key, isKeyLong, messageLeft, messageRight, offsetX, offsetY, priority, reducedPanning, hintCtx, centeredMessage)

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "centeredMessage", 
    "hintCtx", 
    "isKeyLong", 
    "key", 
    "messageLeft", 
    "messageRight", 
    "offsetX", 
    "offsetY", 
    "priority", 
    "reducedPanning", 
    "vKey"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new HintData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new HintData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.centeredMessage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.hintCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.isKeyLong

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.messageLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.messageRight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.offsetX

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.offsetY

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.priority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.reducedPanning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.vKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_getHint", 
    "_haveHintsLeft", 
    "_shouldDelayHideTimeout", 
    "_updateBattleCounterOnUsed", 
    "_updateCounterOnBattle", 
    "_updateCounterOnStart", 
    "_updateCounterOnUsed", 
    "isSuitable", 
    "setPeriod", 
    "updateMapping"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin._haveHintsLeft

- Kind: method
- Signature: (setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin._shouldDelayHideTimeout

- Kind: method
- Signature: (activeHint, btnID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin._updateBattleCounterOnUsed

- Kind: method
- Signature: (settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin._updateCounterOnBattle

- Kind: method
- Signature: (cls, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin._updateCounterOnStart

- Kind: method
- Signature: (setting, dayCoolDown, battleCoolDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin._updateCounterOnUsed

- Kind: method
- Signature: (settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin.updateMapping

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPriority

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_COMMUNICATION", 
    "DEV_MAPS", 
    "DYN_SQUAD", 
    "HELP", 
    "MAPBOX", 
    "PILLBOX", 
    "QUESTS", 
    "RADAR", 
    "RESERVES", 
    "SIEGE", 
    "TRAJECTORY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin._logger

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.getReadableKey

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.getVirtualKey

- Kind: function
- Signature: (command)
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

- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin._DynSquadHintPlugin__addHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin._DynSquadHintPlugin__areOtherIndicatorsShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin._DynSquadHintPlugin__canShowHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin._DynSquadHintPlugin__onDynSquadCreatedOrJoined (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin._DynSquadHintPlugin__onHintTimeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin._DynSquadHintPlugin__onToggleVoipChannel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin._DynSquadHintPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin._DynSquadHintPlugin__removeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin._DynSquadHintPlugin__updateHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin.updateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.DynSquadHintPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.centeredMessage (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.hintCtx (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.isKeyLong (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.key (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.messageLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.messageRight (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.offsetX (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.offsetY (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.priority (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.reducedPanning (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData.vKey (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin._haveHintsLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin._shouldDelayHideTimeout (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin._updateBattleCounterOnUsed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin._updateCounterOnBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin._updateCounterOnStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin._updateCounterOnUsed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin.updateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPanelPlugin — INHERITS → gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.HintPriority — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin — IMPORTS → CommandMapping (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin — IMPORTS → VOIP (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:20Z | runtime_introspection | Read-only REPL inventory: 155 symbols and 153 relationships.
