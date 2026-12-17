# fun_random.gui.impl.lobby.hangar.fun_random_hangar runtime API

- Module: fun_random.gui.impl.lobby.hangar.fun_random_hangar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:52Z
- Symbols: 417
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.lobby.hangar.fun_random_hangar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "AccountSettings", 
    "AccountStyles", 
    "ClientSelectableCameraObject", 
    "CrewPresenter", 
    "DynamicEconomicsPresenter", 
    "EVENT_BUS_SCOPE", 
    "FUN_RANDOM_BANNER_LAST_VISITED_SEASON_BORDER", 
    "FunRandomCarouselFilter", 
    "FunRandomHangar", 
    "FunRandomHangarWindow", 
    "FunRandomLoadoutPresenter", 
    "FunRandomModeStatePresenter", 
    "FunRandomModifiersPresenter", 
    "FunRandomUserMissionsPresenter", 
    "FunRandomVehicleFiltersDataProvider", 
    "FunRandomVehicleInventoryPresenter", 
    "FunRandomVehiclesFilterComponent", 
    "FunRandomVehiclesInfoPresenter", 
    "FunSubModeAccountSettings", 
    "FunSubModesState", 
    "FunSubModesWatcher", 
    "HANGAR_KEY_BINDINGS", 
    "HANGAR_LOADING_STATE", 
    "HANGAR_VIEW_SETTINGS", 
    "HangarSelectableLogic", 
    "HangarSettingsModel", 
    "HangarVehicleParamsPresenter", 
    "HeroTankPresenter", 
    "IRoutableView", 
    "IStatisticsCollector", 
    "KeyBindingsModel", 
    "MainMenuPresenter", 
    "Milestones", 
    "PetObjectTooltipPresenter", 
    "R", 
    "RANDOM_HANGAR_SOUND_SPACE", 
    "REQ_CRITERIA", 
    "RandomHangarBlur", 
    "RouterModel", 
    "SettingsPresenter", 
    "SpaceInteractionPresenter", 
    "SubstateRouter", 
    "TeaserPresenter", 
    "UNKNOWN_EVENT_ID", 
    "VehicleMenuPresenter", 
    "VehiclesStatisticsPresenter", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "absolute_import", 
    "app_getter", 
    "dependency", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_playerEvents", 
    "getLobbyStateMachine", 
    "getMenuItems", 
    "hasDesiredSubMode", 
    "nextTick", 
    "showLobbyMenu", 
    "typing"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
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

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "key", 
      "command", 
      "commandSectionItems"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4076, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "setting", 
      "force", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ds", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "name", 
      "value", 
      "setting", 
      "force", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "expectedCommand", 
      "expectedKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "newCommand", 
      "commandKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3938, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ruleIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ruleIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3821, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "key", 
      "newCommand"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "oldCommand", 
      "newCommand"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "name", 
      "value", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "content"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "name", 
      "value", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "value", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehIntCD", 
      "modules"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defaultDict", 
      "savedDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_AccountStyles__onCacheResync", 
    "_AccountStyles__updateCriteria", 
    "_customizationService", 
    "_itemsCache", 
    "criteria", 
    "destroy", 
    "initialize", 
    "recalculate", 
    "vehiclesWith3DStyles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles._AccountStyles__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/account_styles.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles._AccountStyles__updateCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/account_styles.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/account_styles.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/account_styles.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles.recalculate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/account_styles.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles.vehiclesWith3DStyles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "allCameraObjects", 
    "deselectAll", 
    "hangarSpace", 
    "onDeselect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onSelect", 
    "setState", 
    "state", 
    "switchCamera"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.deselectAll

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.onDeselect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.onSelect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "instantly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.switchCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "clickedObject", 
      "cameraName", 
      "instantly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "_CrewPresenter__addBonusSkills", 
    "_CrewPresenter__addMajorSkills", 
    "_CrewPresenter__addPerkModel", 
    "_CrewPresenter__addSkills", 
    "_CrewPresenter__buildConfirmationMessage", 
    "_CrewPresenter__calcOptDeviceBonuses", 
    "_CrewPresenter__calcVehicleBonusDetails", 
    "_CrewPresenter__calcVehicleBooster", 
    "_CrewPresenter__createVehicleBonusDetail", 
    "_CrewPresenter__findLessMasteredTman", 
    "_CrewPresenter__getIdleCrewState", 
    "_CrewPresenter__getPerkState", 
    "_CrewPresenter__getVehicleCrewBoosters", 
    "_CrewPresenter__idleCrewXPUpdated", 
    "_CrewPresenter__isTankmanTrainedForVehicle", 
    "_CrewPresenter__itemsCache", 
    "_CrewPresenter__lobbyContext", 
    "_CrewPresenter__onAccelerateCrewTrainingConfirmed", 
    "_CrewPresenter__onCacheResync", 
    "_CrewPresenter__onDogMoreInfoClick", 
    "_CrewPresenter__onOpenBarracks", 
    "_CrewPresenter__onOpenCrew", 
    "_CrewPresenter__onToggleAcceleratedTraining", 
    "_CrewPresenter__onToggleIntensiveTraining", 
    "_CrewPresenter__onVehicleChanged", 
    "_CrewPresenter__onWotPlusStatusChanged", 
    "_CrewPresenter__setBrotherhoodBonus", 
    "_CrewPresenter__setCommanderBonus", 
    "_CrewPresenter__setEquipmentsBonuses", 
    "_CrewPresenter__updateAcceleratedTraining", 
    "_CrewPresenter__updateCrewModel", 
    "_CrewPresenter__updateIntensiveTraining", 
    "_CrewPresenter__updateModel", 
    "_CrewPresenter__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createTankmanModel", 
    "_getCallbacks", 
    "_getCrewPanelState", 
    "_getEvents", 
    "_onConfigModelUpdated", 
    "_onLoading", 
    "appLoader", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__addBonusSkills

- Kind: method
- Signature: (self, tman, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tman", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__addMajorSkills

- Kind: method
- Signature: (self, tman, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tman", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__addPerkModel

- Kind: method
- Signature: (self, skill, state, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "skill", 
      "state", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__addSkills

- Kind: method
- Signature: (self, tman, skills, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tman", 
      "skills", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__buildConfirmationMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__calcOptDeviceBonuses

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__calcVehicleBonusDetails

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__calcVehicleBooster

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__createVehicleBonusDetail

- Kind: method
- Signature: (self, name, bonusType, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "bonusType", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__findLessMasteredTman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__getIdleCrewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__getPerkState

- Kind: method
- Signature: (skill, tman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "skill", 
      "tman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__getVehicleCrewBoosters

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__idleCrewXPUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__isTankmanTrainedForVehicle

- Kind: method
- Signature: (tman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onAccelerateCrewTrainingConfirmed

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onDogMoreInfoClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onOpenBarracks

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onOpenCrew

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onToggleAcceleratedTraining

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onToggleIntensiveTraining

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onWotPlusStatusChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__setBrotherhoodBonus

- Kind: method
- Signature: (self, model, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "tankman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__setCommanderBonus

- Kind: method
- Signature: (self, model, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "tankman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__setEquipmentsBonuses

- Kind: method
- Signature: (self, man, tankman, battleBoosterBonus, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "man", 
      "tankman", 
      "battleBoosterBonus", 
      "vehicleBonusDetails", 
      "vehicleCrewBoosterBonusDetails", 
      "optDeviceBonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__updateAcceleratedTraining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__updateCrewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__updateIntensiveTraining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._createTankmanModel

- Kind: method
- Signature: (self, tman, battleBoosterBonus, isQuickTrainingEnabled, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "tman", 
      "battleBoosterBonus", 
      "isQuickTrainingEnabled", 
      "vehicleBonusDetails", 
      "vehicleCrewBoosterBonusDetails", 
      "optDeviceBonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._getCrewPanelState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_DynamicEconomicsPresenter__hangarGuiCtrl", 
    "_DynamicEconomicsPresenter__lobbyContext", 
    "_DynamicEconomicsPresenter__onServerSettingsChanged", 
    "_DynamicEconomicsPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._DynamicEconomicsPresenter__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._DynamicEconomicsPresenter__updateModel

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/dynamic_economics_presenter.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/dynamic_economics_presenter.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/dynamic_economics_presenter.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/dynamic_economics_presenter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/dynamic_economics_presenter.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/dynamic_economics_presenter.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FUN_RANDOM_BANNER_LAST_VISITED_SEASON_BORDER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomCarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_FunRandomHangar__app", 
    "_FunRandomHangar__createSelectableLogic", 
    "_FunRandomHangar__escapeHandler", 
    "_FunRandomHangar__initializeSubSystems", 
    "_FunRandomHangar__onSubModeChanged", 
    "_FunRandomHangar__processAccountSettings", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getChildComponents", 
    "_onLoading", 
    "_onShown", 
    "_subscribe", 
    "_unsubscribe", 
    "blur", 
    "getRouterModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._FunRandomHangar__app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._FunRandomHangar__createSelectableLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/fun_random_hangar.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._FunRandomHangar__escapeHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/fun_random_hangar.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._FunRandomHangar__initializeSubSystems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/fun_random_hangar.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._FunRandomHangar__onSubModeChanged

- Kind: method
- Signature: (self, funSelectionEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "funSelectionEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/fun_random_hangar.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._FunRandomHangar__processAccountSettings

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/fun_random_hangar.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/fun_random_hangar.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/fun_random_hangar.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/fun_random_hangar.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/fun_random_hangar.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/fun_random_hangar.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar.blur

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/fun_random_hangar.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangarWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_onReady", 
    "_statsCollector"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangarWindow._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangarWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/fun_random_hangar.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_FunRandomLoadoutPresenter__onSubModeChanged", 
    "_STATES_OBSERVER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController", 
    "_getChildComponents", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._FunRandomLoadoutPresenter__onSubModeChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_loadout_presenter.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._createAmmunitionGroupsController

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_loadout_presenter.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_loadout_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_loadout_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_loadout_presenter.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_FunRandomModeStatePresenter__invalidateAll", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter._FunRandomModeStatePresenter__invalidateAll

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_mode_state_presenter.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_mode_state_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_mode_state_presenter.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "_updateData", 
    "createToolTipContent", 
    "getModifiersDataProvider"
  ], 
  "bases": [
    "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_modifiers_presenter.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_modifiers_presenter.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter._updateData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_modifiers_presenter.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_modifiers_presenter.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter.getModifiersDataProvider

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomUserMissionsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CHILDREN", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomUserMissionsPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomUserMissionsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_user_missions_presenter.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleFiltersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getBaseSpecialSection"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleFiltersDataProvider._getBaseSpecialSection

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_vehicle_filters_presenter.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_autoSelectVehicle", 
    "createToolTip"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_inventory_presenter.VehicleInventoryPresenter", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter._autoSelectVehicle

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_vehicle_inventory_presenter.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_FunRandomVehiclesFilterComponent__createCriteria", 
    "_FunRandomVehiclesFilterComponent__getSubModeCriteria", 
    "_FunRandomVehiclesFilterComponent__onSubModeChanged", 
    "destroy", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__createCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/base/fun_vehicles_filter_component.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__getSubModeCriteria

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__onSubModeChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/base/fun_vehicles_filter_component.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/base/fun_vehicles_filter_component.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/base/fun_vehicles_filter_component.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesInfoPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_toModelItem"
  ], 
  "bases": [
    "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesInfoPresenter._toModelItem

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_vehicles_info_presenter.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getSettings", 
    "isInfoPageShown", 
    "setInfoPageShown", 
    "setSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings.getSettings

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/fun_account_settings.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings.isInfoPageShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/fun_account_settings.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings.setInfoPageShown

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/fun_account_settings.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings.setSettings

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/fun_account_settings.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AFTER_SEASON", 
    "AVAILABLE", 
    "BEFORE_SEASON", 
    "BEFORE_STATES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "HIDDEN_ENTRY_STATES", 
    "HIDDEN_SELECTOR_STATES", 
    "INNER_STATES", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "SINGLE_FROZEN", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "subModesIDs", 
      "isOrdered"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModesIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "subModesWatcher", 
      "subModeID"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HANGAR_KEY_BINDINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HANGAR_LOADING_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CONNECTED", 
    "COUNT", 
    "DISCONNECTED", 
    "FINISH_LOADING_SPACE", 
    "FINISH_LOADING_TUTORIAL", 
    "FINISH_LOADING_VEHICLE", 
    "HANGAR_READY", 
    "HANGAR_UI_READY", 
    "LOGIN", 
    "QUESTS_SYNC", 
    "SHOW_GUI", 
    "START_LOADING_SPACE", 
    "START_LOADING_TUTORIAL", 
    "START_LOADING_VEHICLE", 
    "TRAINING_UI_READY", 
    "USER_SERVER_SETTINGS_SYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HANGAR_VIEW_SETTINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_HangarSelectableLogic__fade3DEntity", 
    "_HangarSelectableLogic__hangarSpace", 
    "_HangarSelectableLogic__highlight3DEntity", 
    "_HangarSelectableLogic__onMouseEnter", 
    "_filterEntity", 
    "_onMouseDown", 
    "_onMouseEnter", 
    "_onMouseExit", 
    "_onMouseUp", 
    "_onNotifyCursorOver3dScene", 
    "fini", 
    "init"
  ], 
  "bases": [
    "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._filterEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._onMouseDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._onMouseEnter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._onMouseExit

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._onMouseUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._onNotifyCursorOver3dScene

- Kind: method
- Signature: (self, isCursorOver3dScene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCursorOver3dScene"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "allVehicles", 
    "getAllVehiclesType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/hangar_settings_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel.allVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel.getAllVehiclesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/hangar_settings_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_HangarVehicleParamsPresenter__loadoutController", 
    "_HangarVehicleParamsPresenter__onInteractorUpdated", 
    "_HangarVehicleParamsPresenter__onItemUpdated", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getAdvancedParamTooltip", 
    "_getComparator", 
    "_getDefaultVehicle", 
    "_getEvents", 
    "_getVehicle", 
    "_isAdditionalValueEnabled", 
    "_isExtraParamEnabled", 
    "updateModel"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onInteractorUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onItemUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._getAdvancedParamTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._getDefaultVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._isAdditionalValueEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._isExtraParamEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter.updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_HeroTankPresenter__clearMarkers", 
    "_HeroTankPresenter__fillHeroTank", 
    "_HeroTankPresenter__getCorrectedMarkerPosition", 
    "_HeroTankPresenter__itemsCache", 
    "_HeroTankPresenter__onCacheResync", 
    "_HeroTankPresenter__space", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._HeroTankPresenter__clearMarkers

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._HeroTankPresenter__fillHeroTank

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._HeroTankPresenter__getCorrectedMarkerPosition

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._HeroTankPresenter__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IRoutableView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IRoutableView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IRoutableView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/routable_view.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.getSessionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "andStop"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.needCollectSessionData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.needCollectSystemData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.noteHangarLoadingState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "initialState", 
      "showSummaryNow"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.noteLastArenaData

- Kind: method
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "arenaTypeID", 
      "arenaUniqueID", 
      "arenaTeam", 
      "randomEvents", 
      "blArenaPeriod"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.update

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getVehicleMenuType", 
    "vehicleMenu"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/key_bindings_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel.getVehicleMenuType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/key_bindings_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel.vehicleMenu

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_MainMenuPresenter__clansMenuItemExists", 
    "_MainMenuPresenter__lobbyContext", 
    "_MainMenuPresenter__onServerSettingsChanged", 
    "_MainMenuPresenter__removeClanIconFromMemory", 
    "_MainMenuPresenter__requestClanEmblem", 
    "_MainMenuPresenter__techTreeEventsListener", 
    "_MainMenuPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_navigateTo", 
    "_onLoading", 
    "onClanEmblem32x32Received", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.shared.view_helpers.emblems.ClanEmblemsHelper", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._MainMenuPresenter__requestClanEmblem

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._MainMenuPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._navigateTo

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter.onClanEmblem32x32Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "emblem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter.onPrbEntitySwitched

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.Milestones

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "CONNECTION", 
    "DISCOUNTS", 
    "DOSSIER", 
    "ENTER", 
    "HANGAR_READY", 
    "HANGAR_SPACE", 
    "HANGAR_SPACE_VEHICLE", 
    "HANGAR_UI_READY", 
    "INVENTORY", 
    "LOAD_CONTENT", 
    "ONBOARDING_ENQUEUED", 
    "PLAYER_DATA", 
    "RECYCLE_BIN", 
    "SAVING_PDC", 
    "SHOP", 
    "SYNCHRONIZE", 
    "UPDATE_VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PetObjectTooltipPresenter__getTooltipToShow", 
    "_PetObjectTooltipPresenter__onHoverInEvent", 
    "_PetObjectTooltipPresenter__onHoverOutEvent", 
    "_PetObjectTooltipPresenter__petController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getListeners", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._PetObjectTooltipPresenter__getTooltipToShow

- Kind: method
- Signature: (self, hoveredObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hoveredObj"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverInEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverOutEvent

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RANDOM_HANGAR_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_RandomHangarBlur__blurCtrl", 
    "_RandomHangarBlur__handleSpaceChange", 
    "_RandomHangarBlur__hangarSpace", 
    "destroy", 
    "disable", 
    "enable", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur._RandomHangarBlur__handleSpaceChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/blur.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/blur.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/blur.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/blur.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/blur.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getParams", 
    "getRoute", 
    "navigateBack", 
    "navigateTo", 
    "setParams", 
    "setRoute"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel.getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel.getRoute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel.setParams

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel.setRoute

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_SettingsPresenter__Any", 
    "_SettingsPresenter__fillModel", 
    "_SettingsPresenter__onAccountSettingsUpdated", 
    "_SettingsPresenter__onUpdateSetting", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._SettingsPresenter__Any

- Kind: method
- Signature: (v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "v"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/settings_presenter.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._SettingsPresenter__fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/settings_presenter.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._SettingsPresenter__onAccountSettingsUpdated

- Kind: method
- Signature: (self, settingsKey, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingsKey", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/settings_presenter.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._SettingsPresenter__onUpdateSetting

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/settings_presenter.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/settings_presenter.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/settings_presenter.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fade3DEntityAndHideTT", 
    "_finalize", 
    "_getEvents", 
    "_highlight3DEntityAndShowTT", 
    "_onCursorOver3DScene", 
    "_onLoading", 
    "_onMoveSpace", 
    "onFade3DEntity", 
    "onHighlight3DEntity", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._fade3DEntityAndHideTT

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._highlight3DEntityAndShowTT

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._onCursorOver3DScene

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._onMoveSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter.onFade3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter.onHighlight3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fini", 
    "init", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SALE_PROMO_TYPE", 
    "_TeaserPresenter__clear", 
    "_TeaserPresenter__onClick", 
    "_TeaserPresenter__onClose", 
    "_TeaserPresenter__onImageLoaded", 
    "_TeaserPresenter__onTeaserReceived", 
    "_TeaserPresenter__prepareData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_promoController", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__onClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byUser"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__onImageLoaded

- Kind: method
- Signature: (self, requestedTeaserID, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestedTeaserID", 
      "image"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__onTeaserReceived

- Kind: method
- Signature: (self, teaserData, showCallback, closeCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "teaserData", 
      "showCallback", 
      "closeCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__prepareData

- Kind: method
- Signature: (self, teaserData, promoCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "teaserData", 
      "promoCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.UNKNOWN_EVENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_VehicleMenuPresenter__hangarGuiCtrl", 
    "_VehicleMenuPresenter__hangarSpace", 
    "_VehicleMenuPresenter__initMenuEntries", 
    "_VehicleMenuPresenter__onNavigate", 
    "_VehicleMenuPresenter__onVehicleChanged", 
    "_VehicleMenuPresenter__onVehicleChanging", 
    "_VehicleMenuPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "cameraController", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__initMenuEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onNavigate

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanging

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter.cameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_VehiclesStatisticsPresenter__battlePass", 
    "_VehiclesStatisticsPresenter__convertToStatisticsModel", 
    "_VehiclesStatisticsPresenter__fillVehicles", 
    "_VehiclesStatisticsPresenter__getVehicleStatus", 
    "_VehiclesStatisticsPresenter__isVehicleProBoosted", 
    "_VehiclesStatisticsPresenter__itemsCache", 
    "_VehiclesStatisticsPresenter__onBPVehiclesPointsUpdated", 
    "_VehiclesStatisticsPresenter__onPlatoonMembersUpdate", 
    "_VehiclesStatisticsPresenter__onPrbSwitch", 
    "_VehiclesStatisticsPresenter__onRestBonusUpdated", 
    "_VehiclesStatisticsPresenter__onUpdateVehicles", 
    "_VehiclesStatisticsPresenter__onVehicleClientStateChanged", 
    "_VehiclesStatisticsPresenter__onWotPlusDataChanged", 
    "_VehiclesStatisticsPresenter__platoonCtrl", 
    "_VehiclesStatisticsPresenter__rentalsCtrl", 
    "_VehiclesStatisticsPresenter__restBonusCtrl", 
    "_VehiclesStatisticsPresenter__updateVehicles", 
    "_VehiclesStatisticsPresenter__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getDailyXPFactor", 
    "_getEvents", 
    "_getMaxBpScore", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__convertToStatisticsModel

- Kind: method
- Signature: (self, vehicle, accountRandomStats, prestigeLevel, isProBoosted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicle", 
      "accountRandomStats", 
      "prestigeLevel", 
      "isProBoosted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__fillVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__getVehicleStatus

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__isVehicleProBoosted

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onBPVehiclesPointsUpdated

- Kind: method
- Signature: (self, updates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updates"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPlatoonMembersUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPrbSwitch

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onRestBonusUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onUpdateVehicles

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onVehicleClientStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onWotPlusDataChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__updateVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._getDailyXPFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._getMaxBpScore

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.app_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "appLoader"
  ], 
  "bases": [
    "__builtin__.property"
  ]
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.g_currentVehicle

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

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.g_playerEvents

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

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.getLobbyStateMachine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.getMenuItems

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/utils.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.hasDesiredSubMode

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.showLobbyMenu

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._getValue (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._readSection (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._readUserSection (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._setValue (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.clearCache (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.clearVersionedRules (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.completeVersionedRules (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.convert (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getBattleHints (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getCounters (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getFavorites (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getFilter (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getFilterDefault (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getFilterDefaults (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getManualData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getNewbieHints (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getNotificationDefault (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getNotifications (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getSettingsDefault (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getUIFlag (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.isCleanPC (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.rebindKey (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setBattleHints (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setCounters (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setFavorites (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setFilter (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setManualData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setNewbieHints (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setNotifications (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setUIFlag (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles._AccountStyles__onCacheResync (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles._AccountStyles__updateCriteria (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles.destroy (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles.initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles.recalculate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles.criteria (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles.vehiclesWith3DStyles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles — INHERITS → gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.setState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.state (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject — INHERITS → ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__addBonusSkills (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__addMajorSkills (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__addPerkModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__addSkills (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__buildConfirmationMessage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__calcOptDeviceBonuses (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__calcVehicleBonusDetails (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__calcVehicleBooster (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__createVehicleBonusDetail (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__findLessMasteredTman (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__getIdleCrewState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__getPerkState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__getVehicleCrewBoosters (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__idleCrewXPUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__isTankmanTrainedForVehicle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onAccelerateCrewTrainingConfirmed (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onCacheResync (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onDogMoreInfoClick (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onOpenBarracks (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onOpenCrew (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onToggleAcceleratedTraining (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onToggleIntensiveTraining (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onVehicleChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__setBrotherhoodBonus (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__setCommanderBonus (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__setEquipmentsBonuses (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__updateAcceleratedTraining (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__updateCrewModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__updateIntensiveTraining (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__updateModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._createTankmanModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._getCallbacks (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._getCrewPanelState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._onConfigModelUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter.createToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter.finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._DynamicEconomicsPresenter__onServerSettingsChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._DynamicEconomicsPresenter__updateModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._getListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter.onPrbEntitySwitched (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomCarouselFilter — INHERITS → gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangarWindow — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangarWindow._onReady (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangarWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._FunRandomHangar__createSelectableLogic (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._FunRandomHangar__escapeHandler (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._FunRandomHangar__initializeSubSystems (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._FunRandomHangar__onSubModeChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._FunRandomHangar__processAccountSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._getChildComponents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._onShown (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._subscribe (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._unsubscribe (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar.getRouterModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._FunRandomHangar__app (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar.blur (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar — INHERITS → gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._FunRandomLoadoutPresenter__onSubModeChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._createAmmunitionGroupsController (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._getChildComponents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._subscribe (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._unsubscribe (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter._FunRandomModeStatePresenter__invalidateAll (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter._getCallbacks (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter._updateData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter.getModifiersDataProvider (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter — INHERITS → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomUserMissionsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomUserMissionsPresenter._getChildComponents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomUserMissionsPresenter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomUserMissionsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleFiltersDataProvider — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleFiltersDataProvider._getBaseSpecialSection (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleFiltersDataProvider — INHERITS → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter._autoSelectVehicle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter.createToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter — INHERITS → gui.impl.lobby.hangar.presenters.vehicle_inventory_presenter.VehicleInventoryPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__createCriteria (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__getSubModeCriteria (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__onSubModeChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent.destroy (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent.initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent — INHERITS → gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesInfoPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesInfoPresenter._toModelItem (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesInfoPresenter — INHERITS → gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings.isInfoPageShown (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings.setInfoPageShown (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesState — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HANGAR_LOADING_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._filterEntity (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._onMouseDown (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._onMouseEnter (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._onMouseExit (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._onMouseUp (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic.fini (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic.init (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic — INHERITS → hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel.getAllVehiclesType (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel.allVehicles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onInteractorUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onItemUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._getAdvancedParamTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._getComparator (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._getDefaultVehicle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._getVehicle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._isAdditionalValueEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._isExtraParamEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter.updateModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter — INHERITS → gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._HeroTankPresenter__clearMarkers (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._HeroTankPresenter__fillHeroTank (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._HeroTankPresenter__getCorrectedMarkerPosition (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._HeroTankPresenter__onCacheResync (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._getListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IRoutableView — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.IRoutableView.getRouterModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IRoutableView — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.fini (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.getSessionData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.getStatistics (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.init (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.reset (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.start (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.stop (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.update (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel.getVehicleMenuType (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel.vehicleMenu (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._MainMenuPresenter__requestClanEmblem (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._MainMenuPresenter__updateModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._getCallbacks (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._navigateTo (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter.onClanEmblem32x32Received (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter.onPrbEntitySwitched (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter — INHERITS → gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.Milestones — INHERITS → __builtin__.str (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.Milestones — INHERITS → gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._PetObjectTooltipPresenter__getTooltipToShow (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverInEvent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverOutEvent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._getListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter.createToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur._RandomHangarBlur__handleSpaceChange (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur.destroy (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur.disable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur.enable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur.init (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel.getParams (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel.getRoute (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel.setParams (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel.setRoute (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._SettingsPresenter__Any (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._SettingsPresenter__fillModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._SettingsPresenter__onAccountSettingsUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._SettingsPresenter__onUpdateSetting (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._fade3DEntityAndHideTT (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._highlight3DEntityAndShowTT (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._onCursorOver3DScene (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._onMoveSpace (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter.onFade3DEntity (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter.onHighlight3DEntity (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter.fini (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter.init (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter.isObservingState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter.onEnterState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__clear (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__onClick (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__onClose (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__onImageLoaded (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__onTeaserReceived (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__prepareData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter.prepare (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__initMenuEntries (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onNavigate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanging (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__updateModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter.cameraController (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__convertToStatisticsModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__fillVehicles (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__getVehicleStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__isVehicleProBoosted (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onBPVehiclesPointsUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPlatoonMembersUpdate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPrbSwitch (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onRestBonusUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onUpdateVehicles (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onVehicleClientStateChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onWotPlusDataChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__updateVehicles (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._getDailyXPFactor (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._getMaxBpScore (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._constructChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._getChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._getChildComponents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._getRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._initChildren (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._prepareChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._prepareChildren (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._registerChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._removeChildren (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._setChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._unregisterChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.getChildByPosId (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.isEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.prepare (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.setEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.dependencies (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.dependents (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl._onClosed (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl._onDecoratorReady (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl._onMinimize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl.cascade (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl.center (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl.move (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl.area (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl.windowModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.app_getter — INHERITS → __builtin__.property (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar — IMPORTS → gui.shared.events (Runtime module namespace reference)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar — IMPORTS → helpers.dependency (Runtime module namespace reference)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:52Z | runtime_introspection | Read-only REPL inventory: 417 symbols and 425 relationships.
