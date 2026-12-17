# gui.game_control.platoon_controller runtime API

- Module: gui.game_control.platoon_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:42Z
- Symbols: 676
- Resources: 0

## Runtime symbols

### gui.game_control.platoon_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 88, 
  "attribute_names": [
    "AccountSettings", 
    "AutoSearchUnitCtx", 
    "BigWorld", 
    "CACHE_SYNC_REASON", 
    "CGF", 
    "CallbackDelayer", 
    "Configs", 
    "EPlatoonButtonState", 
    "EPlatoonLayout", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GAME", 
    "GUI_ITEM_TYPE", 
    "GUI_START_BEHAVIOR", 
    "GuiSettingsBehavior", 
    "HARDWARE_SCORE_PARAMS", 
    "HangarCameraSystem", 
    "IEventsCache", 
    "IGlobalListener", 
    "IGuiLoader", 
    "IHangarGuiController", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILobbyContext", 
    "IPlatoonController", 
    "ISettingsCore", 
    "LeavePrbAction", 
    "MessengerEntry", 
    "OnceOnlyHints", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_ALIASES", 
    "PREBATTLE_TYPE", 
    "PlatoonController", 
    "PlatoonTank", 
    "PlatoonTankInfo", 
    "PopoverParams", 
    "Position", 
    "PrbAction", 
    "PrbEntityInfo", 
    "QUEUE_TYPE", 
    "QUEUE_TYPE_TO_PREBATTLE_ACTION_NAME", 
    "QUEUE_TYPE_TO_PREBATTLE_TYPE", 
    "R", 
    "REQUEST_TYPE", 
    "SETTINGS_SECTIONS", 
    "SoundGroups", 
    "SquadInfo", 
    "SquadManStates", 
    "TYPE_CHECKING", 
    "UNIT_FILTER", 
    "UNIT_ROLE", 
    "UnitAssemblerSearchFlags", 
    "UnitEntity", 
    "UnitPermissions", 
    "VOIP", 
    "_FilterExpander", 
    "_MAX_SLOT_COUNT_FOR_PLAYER_RESORTING", 
    "_MIN_PERF_PRESET_NAME", 
    "_logger", 
    "_unitMembersDisplayOrder", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "buildCurrentLayouts", 
    "channel_num_gen", 
    "collectReadyVehicleChekers", 
    "collectUnitMembersOrderKey", 
    "convertTierFilterToList", 
    "dependency", 
    "ePlatoonLayouts", 
    "events", 
    "extendTiersFilter", 
    "findFirst", 
    "functions", 
    "g_currentVehicle", 
    "g_eventBus", 
    "logging", 
    "makeVehicleVO", 
    "messages", 
    "namedtuple", 
    "prb_getters", 
    "range", 
    "settings", 
    "toRomanRangeString", 
    "viewitems", 
    "viewvalues", 
    "vo_converters"
  ]
}

### gui.game_control.platoon_controller.AccountSettings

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

### gui.game_control.platoon_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings", 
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

### gui.game_control.platoon_controller.AutoSearchUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_AutoSearchUnitCtx__action", 
    "_AutoSearchUnitCtx__vehTypes", 
    "getAction", 
    "getActionName", 
    "getRequestType", 
    "getVehTypes", 
    "isRequestToStart"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.game_control.platoon_controller.AutoSearchUnitCtx.getAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AutoSearchUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.AutoSearchUnitCtx.getActionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AutoSearchUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.AutoSearchUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AutoSearchUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.AutoSearchUnitCtx.getVehTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AutoSearchUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.AutoSearchUnitCtx.isRequestToStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.AutoSearchUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.platoon_controller.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.game_control.platoon_controller.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.platoon_controller.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.platoon_controller.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.platoon_controller.EPlatoonButtonState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CREATE_STATE", 
    "IN_PLATOON_STATE", 
    "SEARCHING_STATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.platoon_controller.EPlatoonLayout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MEMBER", 
    "SEARCH", 
    "WELCOME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.platoon_controller.EVENT_BUS_SCOPE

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

### gui.game_control.platoon_controller.GAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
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

### gui.game_control.platoon_controller.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.platoon_controller.GUI_START_BEHAVIOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.platoon_controller.GuiSettingsBehavior

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BIRTHDAY_CALENDAR_INTRO_SHOWED", 
    "CLAN_SUPPLY_INTRO_SHOWN", 
    "COMP7_YEARLY_ANIMATION_SEEN", 
    "CREW_MENTORING_LICENSE_AWARDS_SHOWN", 
    "CREW_PE_WELCOME_SHOWN", 
    "DISPLAY_PLATOON_MEMBER_CLICKED", 
    "FREE_XP_INFO_DIALOG_SHOWED", 
    "IS_PRESTIGE_ONBOARDING_VIEWED", 
    "PRESTIGE_FIRST_ENTRY_NOTIFICATION_SHOWN", 
    "RANKED_WELCOME_VIEW_SHOWED", 
    "RANKED_WELCOME_VIEW_STARTED", 
    "VEH_POST_PROGRESSION_UNLOCK_MSG_NEED_SHOW", 
    "W2GT_APPLIED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.platoon_controller.HARDWARE_SCORE_PARAMS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "MAX_PARAMS", 
    "PARAM_CPU_CORES", 
    "PARAM_CPU_SCORE", 
    "PARAM_GPU_MEMORY", 
    "PARAM_GPU_SCORE", 
    "PARAM_GPU_SHARED", 
    "PARAM_RAM", 
    "PARAM_VIRTUAL_MEMORY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.platoon_controller.HangarCameraSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "ActiveCameraAccess", 
    "ActiveCameraIterate", 
    "CameraAccess", 
    "CameraActivated", 
    "CameraFlightAccess", 
    "CameraIterate", 
    "DofAccess", 
    "FlyByAccess", 
    "FovAccess", 
    "IdleAccess", 
    "OrbitAccess", 
    "OrbitActivated", 
    "OrbitIterate", 
    "ParallaxAccess", 
    "Reactions", 
    "ShiftAccess", 
    "TransformAccess", 
    "VehicleToCameraAlignmentAccess", 
    "_HangarCameraSystem__activateDOF", 
    "_HangarCameraSystem__calculateDynamicFov", 
    "_HangarCameraSystem__deactivateCameraComponents", 
    "_HangarCameraSystem__handleLobbyViewMouseEvent", 
    "_HangarCameraSystem__interpolateDOF", 
    "_HangarCameraSystem__interpolateFOV", 
    "_HangarCameraSystem__normaliseAngle", 
    "_HangarCameraSystem__onCameraSwitched", 
    "_HangarCameraSystem__onFlybyFinished", 
    "_HangarCameraSystem__onSetFovSetting", 
    "_HangarCameraSystem__setCameraShift", 
    "_HangarCameraSystem__setupCamera", 
    "_HangarCameraSystem__setupFlightParams", 
    "_HangarCameraSystem__startFlight", 
    "_HangarCameraSystem__switchByCameraName", 
    "_hangarSpace", 
    "_settingsCore", 
    "activateCamera", 
    "activateCameraFlyby", 
    "cameraExists", 
    "deactivateCameraFlyby", 
    "enableMovementByMouse", 
    "enablePlatoonMode", 
    "findCameraGameObjectByName", 
    "getCameraFlyBy", 
    "getCurrentCameraName", 
    "isCameraAdded", 
    "isCameraSwitching", 
    "moveCamera", 
    "onCameraAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onOrbitCameraActivated", 
    "resetCameraTarget", 
    "setDOFParams", 
    "setMinDist", 
    "switchByCameraName", 
    "switchToTank", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__activateDOF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Kind: method
- Signature: (self, angle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "angle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Kind: method
- Signature: (self, shiftComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shiftComponent"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__setupCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameObject", 
      "resetTransform", 
      "forceUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Kind: method
- Signature: (self, gameObject, prevCameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObject", 
      "prevCameraName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__startFlight

- Kind: method
- Signature: (self, prevMatrix, targetMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevMatrix", 
      "targetMatrix"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "instantly", 
      "resetTransform", 
      "forceUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.activateCamera

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.activateCameraFlyby

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.cameraExists

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.deactivateCameraFlyby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.enableMovementByMouse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enableRotation", 
      "enableZoom"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.enablePlatoonMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.findCameraGameObjectByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.getCameraFlyBy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.getCurrentCameraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.isCameraAdded

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.isCameraSwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.moveCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "targetPos", 
      "yaw", 
      "pitch", 
      "distance", 
      "duration", 
      "distConstraints"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "0", 
      ""
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.onCameraAdded

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraComponent"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.onOrbitCameraActivated

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraComponent"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.resetCameraTarget

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "duration", 
      "resetRotation", 
      "resetDistance"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.setDOFParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enabled", 
      "dofParams"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.setMinDist

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "instantly", 
      "resetTransform", 
      "forceUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.switchToTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "instantly", 
      "resetTransform"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.HangarCameraSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.platoon_controller.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

### gui.game_control.platoon_controller.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

### gui.game_control.platoon_controller.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

### gui.game_control.platoon_controller.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

### gui.game_control.platoon_controller.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

### gui.game_control.platoon_controller.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.game_control.platoon_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.platoon_controller.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader"
}

### gui.game_control.platoon_controller.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader"
}

### gui.game_control.platoon_controller.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader"
}

### gui.game_control.platoon_controller.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader"
}

### gui.game_control.platoon_controller.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader"
}

### gui.game_control.platoon_controller.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader"
}

### gui.game_control.platoon_controller.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader"
}

### gui.game_control.platoon_controller.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader"
}

### gui.game_control.platoon_controller.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader"
}

### gui.game_control.platoon_controller.IHangarGuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.platoon_controller.IHangarGuiController.currentGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarGuiController"
}

### gui.game_control.platoon_controller.IHangarGuiController.dynamicEconomics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarGuiController"
}

### gui.game_control.platoon_controller.IHangarGuiController.sfController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarGuiController"
}

### gui.game_control.platoon_controller.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.platoon_controller.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

### gui.game_control.platoon_controller.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

### gui.game_control.platoon_controller.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

### gui.game_control.platoon_controller.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

### gui.game_control.platoon_controller.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

### gui.game_control.platoon_controller.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

### gui.game_control.platoon_controller.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

### gui.game_control.platoon_controller.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

### gui.game_control.platoon_controller.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

### gui.game_control.platoon_controller.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

### gui.game_control.platoon_controller.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

### gui.game_control.platoon_controller.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.game_control.platoon_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IItemsCache"
}

### gui.game_control.platoon_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IItemsCache"
}

### gui.game_control.platoon_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IItemsCache"
}

### gui.game_control.platoon_controller.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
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

### gui.game_control.platoon_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext"
}

### gui.game_control.platoon_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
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
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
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
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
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
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext"
}

### gui.game_control.platoon_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.platoon_controller.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startAutoSearchOnUnitJoin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toggleUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isExit", 
      "ignoreConfirmation", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "mapID", 
      "entity", 
      "currentVehicle", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "platoonTank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xPopoverOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skipAmmocheck", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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

### gui.game_control.platoon_controller.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

### gui.game_control.platoon_controller.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

### gui.game_control.platoon_controller.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

### gui.game_control.platoon_controller.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

### gui.game_control.platoon_controller.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

### gui.game_control.platoon_controller.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.LeavePrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ignoreConfirmation", 
    "isExit", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.platoon_controller.OnceOnlyHints

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "ACCOUNT_BUTTON_HINT", 
    "ACHIEVEMENTS_HANGAR_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT_SMALL", 
    "AMMUNITION_FILTER_HINT", 
    "ANIMATED_DOGTAG_HANGAR_HINT", 
    "ANIMATED_DOGTAG_PROFILE_HINT", 
    "BADGE_PAGE_NEW_SUFFIX_BADGE_HINT", 
    "BATTLE_MATTERS_ENTRY_POINT_BUTTON_HINT", 
    "BATTLE_MATTERS_FIGHT_BUTTON_HINT", 
    "BATTLE_ROYALE_DYNAMIC_PLATOON_SUB_MODE_HINT", 
    "BATTLE_SESSION_UP_BUTTON_TOURNAMENT_HINT", 
    "BLUEPRINTS_RESEARCH_BUTTON_HINT", 
    "BLUEPRINTS_RESEARCH_CONVERT_BUTTON_HINT", 
    "BLUEPRINTS_SWITCHBUTTON_HINT", 
    "BLUEPRINTS_TECHTREE_CONVERT_BUTTON_HINT", 
    "BLUEPRINT_SCREEN_CONVERT_FRAGMENT_HINT", 
    "C11N_AUTOPROLONGATION_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_BUTTON_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_BUTTON_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_HINT", 
    "C11N_VEHICLE_LIST_HINT", 
    "COMPARE_MODIFICATIONS_PANEL_HINT", 
    "COMPARE_SPECIALIZATION_BUTTON_HINT", 
    "CREW_BOOKS_MENTORING_LICENSE_HINT", 
    "CREW_BOOKS_POST_PROGRESSION_HINT", 
    "CREW_OPERATION_BTN_HINT", 
    "CUSTOMIZATION_SLOTS_HINT", 
    "DOGTAG_HANGAR_HINT", 
    "DOGTAG_PROFILE_HINT", 
    "EPIC_RESERVES_SLOT_HINT", 
    "FALLOUT_QUESTS_TAB", 
    "FL_SCENARIO_HINT", 
    "FL_SCENARIO_HINT_SMALL", 
    "HANGAR_HAVE_NEW_BADGE_HINT", 
    "HANGAR_HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HANGAR_MANUAL_HINT", 
    "HAVE_NEW_BADGE_HINT", 
    "HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HERO_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "HOLD_SHEET_HINT", 
    "MAPS_TRAINING_NEWBIE_HINT", 
    "MODERNIZED_SETUP_TAB_HINT", 
    "MODE_SELECTOR_WIDGETS_BTN_HINT", 
    "NEW_C11N_SECTION_HINT", 
    "OPT_DEV_DRAG_AND_DROP_HINT", 
    "PAUSE_HINT", 
    "PERSONAL_TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "PLATOON_BTN_HINT", 
    "RESEARCH_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "SESSION_STATS_OPEN_BTN_HINT", 
    "SESSION_STATS_SETTINGS_BTN_HINT", 
    "SHOP_TRADE_IN_HINT", 
    "SOUND_BUTTONEX_HINT", 
    "SUMMARY_CUSTOMIZATION_BUTTON_HINT", 
    "SWITCH_EQUIPMENT_AUXILIARY_LOADOUT_HINT", 
    "SWITCH_EQUIPMENT_ESSENTIALS_LOADOUT_HINT", 
    "TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VDAY_DIFFICULTY_HINT", 
    "VEHICLE_C11N_FILTER_HINT", 
    "VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VEHICLE_PREVIEW_MODULES_BUTTON_HINT", 
    "VEHICLE_PREVIEW_POST_PROGRESSION_BUTTON_HINT", 
    "VEH_COMPARE_CONFIG_HINT", 
    "WOTPLUS_HANGAR_HINT", 
    "WOTPLUS_PROFILE_HINT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.platoon_controller.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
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

### gui.game_control.platoon_controller.PREBATTLE_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.platoon_controller.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.game_control.platoon_controller.PlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 123, 
  "attribute_names": [
    "DROPDOWN_HALF_WIDTH", 
    "DROPDOWN_Y_OFFSET", 
    "QUEUE_INFO_UPDATE_DELAY", 
    "SQUAD_SIZE_SELECT_PREBATTLE_TYPES", 
    "_PlatoonController__addPlayerJoinNotification", 
    "_PlatoonController__addPlayerNotification", 
    "_PlatoonController__cacheAvailableVehicles", 
    "_PlatoonController__calculateDropdownMove", 
    "_PlatoonController__checkForSettingsModification", 
    "_PlatoonController__checkOtherPlatoonMembersReady", 
    "_PlatoonController__clearPlatoonTankInfo", 
    "_PlatoonController__closeSendInviteView", 
    "_PlatoonController__destroy", 
    "_PlatoonController__doSelect", 
    "_PlatoonController__eventsCache", 
    "_PlatoonController__fireOnAutoSearchCooldownChanged", 
    "_PlatoonController__getFilters", 
    "_PlatoonController__getNotReadyPlayersCount", 
    "_PlatoonController__getPlayerCount", 
    "_PlatoonController__getPlayers", 
    "_PlatoonController__getSearchFlagByDBID", 
    "_PlatoonController__getView", 
    "_PlatoonController__handleSetPrebattleCoolDown", 
    "_PlatoonController__hangarGuiCtrl", 
    "_PlatoonController__hangarSpace", 
    "_PlatoonController__hasEnoughSlots", 
    "_PlatoonController__isViewProperPrbType", 
    "_PlatoonController__itemsCache", 
    "_PlatoonController__jumpToBattleMode", 
    "_PlatoonController__lobbyContext", 
    "_PlatoonController__onAppResolutionChanged", 
    "_PlatoonController__onChannelControllerInited", 
    "_PlatoonController__onHangarSpaceCreate", 
    "_PlatoonController__onServerSettingsChanged", 
    "_PlatoonController__onSettingsApplied", 
    "_PlatoonController__onSettingsChanged", 
    "_PlatoonController__onUnitPlayersListChanged", 
    "_PlatoonController__onVehicleStateChanged", 
    "_PlatoonController__platoonTankDestroyed", 
    "_PlatoonController__platoonTankLoaded", 
    "_PlatoonController__removeAccFromPositions", 
    "_PlatoonController__settingsCore", 
    "_PlatoonController__shouldChangeToRandomAndShowWindow", 
    "_PlatoonController__showWindow", 
    "_PlatoonController__startAutoSearchCallback", 
    "_PlatoonController__startListening", 
    "_PlatoonController__stopListening", 
    "_PlatoonController__unitMgrOnUnitJoined", 
    "_PlatoonController__unitMgrOnUnitLeft", 
    "_PlatoonController__updateDisplaySlotsIndices", 
    "_PlatoonController__updateDisplaySlotsIndicesFor2Players", 
    "_PlatoonController__updateDisplaySlotsIndicesForPlayers", 
    "_PlatoonController__updateExpanderSearchFlags", 
    "_PlatoonController__updatePlatoonTankInfo", 
    "_PlatoonController__updateUserSearchFlagsOnAvailableTiers", 
    "_PlatoonController__validateSystemReq", 
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlatoonStateForSquadVO", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "hsSpaceDestroy", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAccountBecomeNonPlayer", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "onUnitFlagsChanged", 
    "onUnitMembersListChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerBecomeCreator", 
    "onUnitPlayerInfoChanged", 
    "onUnitPlayerOnlineStatusChanged", 
    "onUnitPlayerProfileVehicleChanged", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerStateChanged", 
    "onUnitRosterChanged", 
    "onUnitSearchFlagsChanged", 
    "onUnitVehiclesChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IPlatoonController", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__addPlayerJoinNotification

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__addPlayerNotification

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "key", 
      "pInfo", 
      "tierRange"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__cacheAvailableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkVehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__calculateDropdownMove

- Kind: method
- Signature: (self, xOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__checkForSettingsModification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__checkOtherPlatoonMembersReady

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__clearPlatoonTankInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__closeSendInviteView

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__destroy

- Kind: method
- Signature: (self, hideOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__doSelect

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__fireOnAutoSearchCooldownChanged

- Kind: method
- Signature: (self, isInCooldown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInCooldown"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__getFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__getNotReadyPlayersCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__getPlayerCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__getPlayers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__getSearchFlagByDBID

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__getView

- Kind: method
- Signature: (self, ePlatoonLayout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ePlatoonLayout"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__handleSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__hasEnoughSlots

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__isViewProperPrbType

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__jumpToBattleMode

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__onAppResolutionChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__onChannelControllerInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__onHangarSpaceCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__onSettingsApplied

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__onUnitPlayersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__onVehicleStateChanged

- Kind: method
- Signature: (self, updateReason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__platoonTankDestroyed

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__platoonTankLoaded

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__removeAccFromPositions

- Kind: method
- Signature: (self, accID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__shouldChangeToRandomAndShowWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__showWindow

- Kind: method
- Signature: (self, ePlatoonLayout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ePlatoonLayout"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__startAutoSearchCallback

- Kind: method
- Signature: (self, isStarted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isStarted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__unitMgrOnUnitJoined

- Kind: method
- Signature: (self, unitMgrID, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgrID", 
      "prbType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__unitMgrOnUnitLeft

- Kind: method
- Signature: (self, unitMgrID, isFinishedAssembling)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgrID", 
      "isFinishedAssembling"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__updateDisplaySlotsIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__updateDisplaySlotsIndicesFor2Players

- Kind: method
- Signature: (self, players)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "players"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__updateDisplaySlotsIndicesForPlayers

- Kind: method
- Signature: (self, playerIds, maxSlotCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerIds", 
      "maxSlotCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__updateExpanderSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__updatePlatoonTankInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__updateUserSearchFlagsOnAvailableTiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__validateSystemReq

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 847, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.createPlatoon

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.platoon_controller.PlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toggleUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.getPlatoonStateForSquadVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1070, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.hsSpaceDestroy

- Kind: method
- Signature: (self, inited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isExit", 
      "ignoreConfirmation", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.onUnitFlagsChanged

- Kind: method
- Signature: (self, flags, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flags", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.onUnitMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 971, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.onUnitPlayerAdded

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 981, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.onUnitPlayerBecomeCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.onUnitPlayerInfoChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.onUnitPlayerOnlineStatusChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1036, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.onUnitPlayerProfileVehicleChanged

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1064, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.onUnitPlayerRemoved

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.onUnitSearchFlagsChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vInfos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "vInfos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 912, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.processPlatoonActions

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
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

### gui.game_control.platoon_controller.PlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "platoonTank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 839, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xPopoverOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 686, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonController.togglePlayerReadyAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController", 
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

### gui.game_control.platoon_controller.PlatoonTank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_PlatoonTank__getVehicleDescriptorByIntCD", 
    "_PlatoonTank__onPlatoonTankRemove", 
    "_createAppearance", 
    "_hangarSpace", 
    "_onVehicleDestroy", 
    "_onVehicleLoaded", 
    "_platoonCtrl", 
    "_setVisible", 
    "_settingsCore", 
    "_updatePlatoonTank", 
    "getStFrags", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "recreateVehicle", 
    "setEnable"
  ], 
  "bases": [
    "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
  ]
}

### gui.game_control.platoon_controller.PlatoonTank._PlatoonTank__getVehicleDescriptorByIntCD

- Kind: method
- Signature: (vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PlatoonTank.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonTank._PlatoonTank__onPlatoonTankRemove

- Kind: method
- Signature: (self, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PlatoonTank.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonTank._createAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PlatoonTank.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonTank._onVehicleDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PlatoonTank.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonTank._onVehicleLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PlatoonTank.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonTank._setVisible

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PlatoonTank.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonTank._updatePlatoonTank

- Kind: method
- Signature: (self, updatedTankInfoDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updatedTankInfoDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PlatoonTank.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonTank.getStFrags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PlatoonTank.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonTank.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PlatoonTank.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonTank.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PlatoonTank.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonTank.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PlatoonTank.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonTank.recreateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "typeDescriptor", 
      "state", 
      "callback", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "undamaged", 
      "", 
      ""
    ], 
    "filename": "scripts/client/PlatoonTank.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonTank.setEnable

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PlatoonTank.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonTankInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PlatoonTankInfo(canDisplayModel, vehCompDescr, vehOutfitCD, seasonType, marksOnGun, clanDBID, playerName, stFrags)

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "canDisplayModel", 
    "clanDBID", 
    "marksOnGun", 
    "playerName", 
    "seasonType", 
    "stFrags", 
    "vehCompDescr", 
    "vehOutfitCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.platoon_controller.PlatoonTankInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTankInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonTankInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PlatoonTankInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTankInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PlatoonTankInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PlatoonTankInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTankInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.platoon_controller.PlatoonTankInfo.canDisplayModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.PlatoonTankInfo"
}

### gui.game_control.platoon_controller.PlatoonTankInfo.clanDBID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.PlatoonTankInfo"
}

### gui.game_control.platoon_controller.PlatoonTankInfo.marksOnGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.PlatoonTankInfo"
}

### gui.game_control.platoon_controller.PlatoonTankInfo.playerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.PlatoonTankInfo"
}

### gui.game_control.platoon_controller.PlatoonTankInfo.seasonType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.PlatoonTankInfo"
}

### gui.game_control.platoon_controller.PlatoonTankInfo.stFrags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.PlatoonTankInfo"
}

### gui.game_control.platoon_controller.PlatoonTankInfo.vehCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.PlatoonTankInfo"
}

### gui.game_control.platoon_controller.PlatoonTankInfo.vehOutfitCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.PlatoonTankInfo"
}

### gui.game_control.platoon_controller.PopoverParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PopoverParams(bbox, direction)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bbox", 
    "direction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.platoon_controller.PopoverParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PopoverParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PopoverParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PopoverParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PopoverParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PopoverParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PopoverParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PopoverParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.platoon_controller.PopoverParams.bbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.PopoverParams"
}

### gui.game_control.platoon_controller.PopoverParams.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.PopoverParams"
}

### gui.game_control.platoon_controller.Position

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Position(x, y)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "x", 
    "y"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.platoon_controller.Position._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.Position", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.Position._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Position object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.Position", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.Position._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Position object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.Position", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.platoon_controller.Position.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.Position"
}

### gui.game_control.platoon_controller.Position.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.Position"
}

### gui.game_control.platoon_controller.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.platoon_controller.PrbEntityInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PrbEntityInfo(queueType, prebattleType)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "prebattleType", 
    "queueType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.platoon_controller.PrbEntityInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PrbEntityInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PrbEntityInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PrbEntityInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PrbEntityInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.PrbEntityInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PrbEntityInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.PrbEntityInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.platoon_controller.PrbEntityInfo.prebattleType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.PrbEntityInfo"
}

### gui.game_control.platoon_controller.PrbEntityInfo.queueType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.PrbEntityInfo"
}

### gui.game_control.platoon_controller.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.game_control.platoon_controller.REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.platoon_controller.SETTINGS_SECTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "ADVANCED_ACHIEVEMENTS_STORAGE", 
    "AIM_1", 
    "AIM_2", 
    "AIM_3", 
    "AIM_4", 
    "BATTLEPASS_CAROUSEL_FILTER_1", 
    "BATTLE_BORDER_MAP", 
    "BATTLE_COMM", 
    "BATTLE_EVENTS", 
    "BATTLE_HUD", 
    "BATTLE_MATTERS_QUESTS", 
    "BATTLE_PASS_STORAGE", 
    "CAROUSEL_FILTER_1", 
    "CAROUSEL_FILTER_2", 
    "CAROUSEL_FILTER_3", 
    "CAROUSEL_FILTER_3_GROUP", 
    "COMP7_CAROUSEL_FILTER_1", 
    "COMP7_CAROUSEL_FILTER_2", 
    "COMP7_CAROUSEL_FILTER_3", 
    "COMP7_LIGHT_CAROUSEL_FILTER_1", 
    "COMP7_LIGHT_CAROUSEL_FILTER_2", 
    "COMP7_LIGHT_CAROUSEL_FILTER_3", 
    "CONTACTS", 
    "CONTOUR", 
    "CONTROLS", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_LOG", 
    "DOG_TAGS", 
    "EPICBATTLE_CAROUSEL_FILTER_1", 
    "EPICBATTLE_CAROUSEL_FILTER_2", 
    "EPICBATTLE_CAROUSEL_FILTER_3", 
    "EULA_VERSION", 
    "FALLOUT", 
    "FEEDBACK", 
    "FUN_RANDOM_CAROUSEL_FILTER_1", 
    "FUN_RANDOM_CAROUSEL_FILTER_2", 
    "FUN_RANDOM_CAROUSEL_FILTER_3", 
    "GAME", 
    "GAMEPLAY", 
    "GAME_EXTENDED", 
    "GAME_EXTENDED_2", 
    "GRAPHICS", 
    "GUI_START_BEHAVIOR", 
    "HOLIDAY_OPS", 
    "LIMITED_UI_1", 
    "LIMITED_UI_2", 
    "LIMITED_UI_PERMANENT_1", 
    "LIMITED_UI_PERMANENT_2", 
    "MAPBOX_CAROUSEL_FILTER_1", 
    "MAPBOX_CAROUSEL_FILTER_2", 
    "MAPBOX_CAROUSEL_FILTER_3", 
    "MARKERS", 
    "MARKS_ON_GUN", 
    "ONCE_ONLY_HINTS", 
    "ONCE_ONLY_HINTS_2", 
    "ONCE_ONLY_HINTS_3", 
    "ONCE_ONLY_HINTS_GROUP", 
    "PERSONAL_MISSION_3", 
    "PERSONAL_MISSION_4", 
    "QUESTS_PROGRESS", 
    "RANKED_CAROUSEL_FILTER_1", 
    "RANKED_CAROUSEL_FILTER_2", 
    "RANKED_CAROUSEL_FILTER_3", 
    "REFERRAL_PROGRAM", 
    "ROYALE_CAROUSEL_FILTER_1", 
    "ROYALE_CAROUSEL_FILTER_2", 
    "SENIORITY_AWARDS_STORAGE", 
    "SESSION_STATS", 
    "SITUATIONAL_PERKS", 
    "SOUND", 
    "SPG_AIM", 
    "UI_STORAGE", 
    "UI_STORAGE_2", 
    "UI_STORAGE_GROUP", 
    "UNIT_FILTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.platoon_controller.SquadInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SquadInfo(platoonState, squadManStates, commanderIndex)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "commanderIndex", 
    "platoonState", 
    "squadManStates"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.platoon_controller.SquadInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.SquadInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.SquadInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SquadInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.SquadInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.SquadInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SquadInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.SquadInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.platoon_controller.SquadInfo.commanderIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.SquadInfo"
}

### gui.game_control.platoon_controller.SquadInfo.platoonState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.SquadInfo"
}

### gui.game_control.platoon_controller.SquadInfo.squadManStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.SquadInfo"
}

### gui.game_control.platoon_controller.SquadManStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EMPTY", 
    "IN_BATTLE", 
    "NOT_READY", 
    "NOT_READY_PLAYER", 
    "READY", 
    "SEARCHING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.platoon_controller.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.game_control.platoon_controller.UNIT_FILTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.platoon_controller.UNIT_ROLE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ADD_REMOVE_MEMBERS", 
    "AUTO_SEARCH", 
    "CAN_LEAD", 
    "CAN_USE_BOOST_EQUIPMENTS", 
    "CAN_USE_EXTRA_EQUIPMENTS", 
    "CHANGE_LEADERSHIP", 
    "CHANGE_ROSTER", 
    "COMMANDER_UPDATES", 
    "CREATOR", 
    "DEFAULT", 
    "INVITED", 
    "INVITE_KICK_PLAYERS", 
    "IN_ARENA", 
    "IN_AUTO_SEARCH", 
    "LEGIONARY", 
    "MANAGER", 
    "NON_IDLE", 
    "NO_LEGIONARY_CANDIDATES", 
    "OFFLINE", 
    "PRE_ARENA", 
    "SELF_ONLY", 
    "SELF_UNLOCKED", 
    "SOCIAL_ROLES", 
    "START_STOP_BATTLE"
  ], 
  "bases": []
}

### gui.game_control.platoon_controller.UnitAssemblerSearchFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL_VEH_TIERS", 
    "DESTROY_UNIT_ON_ABORT", 
    "NO_FILTER", 
    "USE_VOICE", 
    "VEH_TIER_1", 
    "VEH_TIER_10", 
    "VEH_TIER_11", 
    "VEH_TIER_2", 
    "VEH_TIER_3", 
    "VEH_TIER_4", 
    "VEH_TIER_5", 
    "VEH_TIER_6", 
    "VEH_TIER_7", 
    "VEH_TIER_8", 
    "VEH_TIER_9"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.platoon_controller.UnitEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 97, 
  "attribute_names": [
    "_addClientUnitListeners", 
    "_assign", 
    "_buildPermissions", 
    "_clearVehicle", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createCooldownManager", 
    "_createRequestProcessor", 
    "_createRosterSettings", 
    "_createVehicelsWatcher", 
    "_doStartBattleRequest", 
    "_doStopBattleRequest", 
    "_getRequestHandlers", 
    "_getRequestProcessor", 
    "_getTimeLeftInIdle", 
    "_isInCoolDown", 
    "_reassign", 
    "_removeClientUnitListeners", 
    "_resetPlayerReadiness", 
    "_setReady", 
    "_setVehicle", 
    "_switchActionsValidator", 
    "_switchRosterSettings", 
    "_unassign", 
    "addListener", 
    "assign", 
    "changeComment", 
    "changeDivision", 
    "changeOpened", 
    "closeSlot", 
    "doAction", 
    "doAutoSearch", 
    "doBattleQueue", 
    "doLeadershipNotificationShown", 
    "exitFromQueue", 
    "fini", 
    "getCandidates", 
    "getCensoredComment", 
    "getComment", 
    "getConfirmDialogMeta", 
    "getCooldownTime", 
    "getExtra", 
    "getFlags", 
    "getID", 
    "getMembers", 
    "getPermissions", 
    "getPlayerInfo", 
    "getPlayers", 
    "getReadyStates", 
    "getRoster", 
    "getRosterType", 
    "getShowLeadershipNotification", 
    "getSlotState", 
    "getStats", 
    "getUnit", 
    "getVehiclesInfo", 
    "giveLeadership", 
    "hasLockedState", 
    "init", 
    "initEvents", 
    "invite", 
    "isDynamic", 
    "isInQueue", 
    "isPlayerJoined", 
    "isVehiclesReadyToBattle", 
    "kick", 
    "leave", 
    "lock", 
    "rejoin", 
    "resetPlayerReadiness", 
    "resetPlayerState", 
    "restore", 
    "setPlayerReady", 
    "setReserve", 
    "setRostersSlots", 
    "setVehicle", 
    "setVehicleList", 
    "showGUI", 
    "togglePlayerReadyAction", 
    "unit_onUnitExtraChanged", 
    "unit_onUnitFlagsChanged", 
    "unit_onUnitMembersListChanged", 
    "unit_onUnitPlayerAdded", 
    "unit_onUnitPlayerInfoChanged", 
    "unit_onUnitPlayerProfileVehicleChanged", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitPlayerVehDictChanged", 
    "unit_onUnitPlayersListChanged", 
    "unit_onUnitReadyMaskChanged", 
    "unit_onUnitRosterChanged", 
    "unit_onUnitSearchFlagsChanged", 
    "unit_onUnitSettingChanged", 
    "unit_onUnitSizeChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged", 
    "validateLevels"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitEntity"
  ]
}

### gui.game_control.platoon_controller.UnitEntity._addClientUnitListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._assign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._buildPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "roles", 
      "flags", 
      "isCurrentPlayer", 
      "isPlayerReady", 
      "hasLockedState"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._clearVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._createCooldownManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._createRequestProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._createRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._createVehicelsWatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._doStartBattleRequest

- Kind: method
- Signature: (self, ctx, flags, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "flags", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._doStopBattleRequest

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._getRequestHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._getRequestProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._getTimeLeftInIdle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._isInCoolDown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestType", 
      "callback", 
      "coolDown"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._reassign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._removeClientUnitListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._resetPlayerReadiness

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._setReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._switchActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._switchRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity._unassign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.assign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.changeComment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.changeDivision

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.changeOpened

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.closeSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.doAutoSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "userFilterFlags"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.doBattleQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.doLeadershipNotificationShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.getCandidates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.getCensoredComment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.getComment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 924, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.getCooldownTime

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.getExtra

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.getFlags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.getMembers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1029, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.getPlayerInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.getPlayers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.getReadyStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.getRoster

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1069, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.getRosterType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1061, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.getShowLeadershipNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.getSlotState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIdx", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.getStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.getUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgrID", 
      "safe"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 940, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.getVehiclesInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1077, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.giveLeadership

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 946, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.initEvents

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.invite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.isDynamic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 916, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.isPlayerJoined

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.isVehiclesReadyToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.kick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.lock

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.rejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.resetPlayerReadiness

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.resetPlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.restore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.setPlayerReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.setReserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.setRostersSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.setVehicleList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.togglePlayerReadyAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.platoon_controller.UnitEntity.unit_onUnitExtraChanged

- Kind: method
- Signature: (self, extras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extras"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.unit_onUnitFlagsChanged

- Kind: method
- Signature: (self, prevFlags, nextFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevFlags", 
      "nextFlags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.unit_onUnitMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayerAdded

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "playerData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2077, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayerInfoChanged

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "playerData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2091, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayerProfileVehicleChanged

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayerRemoved

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "playerData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayerRoleChanged

- Kind: method
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "playerID", 
      "prevRoleFlags", 
      "nextRoleFlags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2039, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayerVehDictChanged

- Kind: method
- Signature: (self, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.unit_onUnitReadyMaskChanged

- Kind: method
- Signature: (self, prevMask, nextMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevMask", 
      "nextMask"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.unit_onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.unit_onUnitSearchFlagsChanged

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.unit_onUnitSettingChanged

- Kind: method
- Signature: (self, opCode, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "opCode", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.unit_onUnitSizeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.unit_onUnitVehicleChanged

- Kind: method
- Signature: (self, dbID, vehInvID, vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dbID", 
      "vehInvID", 
      "vehTypeCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.unit_onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "vehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1959, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitEntity.validateLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "canAssignToSlot", 
    "canChangeClosedSlots", 
    "canChangeComment", 
    "canChangeConsumables", 
    "canChangeLeadership", 
    "canChangeRosters", 
    "canChangeUnitState", 
    "canChangeVehicle", 
    "canCreateSquad", 
    "canKick", 
    "canLead", 
    "canReassignToSlot", 
    "canSendInvite", 
    "canSetReady", 
    "canSetVehicle", 
    "canStartAutoSearch", 
    "canStartBattleQueue", 
    "canStealLeadership", 
    "canStopAutoSearch", 
    "canStopBattleQueue", 
    "isCommander"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
  ]
}

### gui.game_control.platoon_controller.UnitPermissions.canAssignToSlot

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions.canChangeClosedSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions.canChangeComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions.canChangeConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions.canChangeLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions.canChangeRosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions.canChangeUnitState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions.canKick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions.canLead

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions.canReassignToSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions.canSetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions.canSetVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions.canStartAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions.canStartBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions.canStealLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions.canStopAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions.canStopBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.UnitPermissions.isCommander

- Kind: method
- Signature: (cls, roles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.UnitPermissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "roles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/permissions.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller._FilterExpander

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_FilterExpander__extendCurrentTierFilter", 
    "_FilterExpander__getExtendDelaysByTiers", 
    "_FilterExpander__getNextDelayByTier", 
    "_FilterExpander__lobbyContext", 
    "_FilterExpander__platoonCtrl", 
    "_FilterExpander__refreshCurrentlySearchedTiers", 
    "getExpandedFilter", 
    "isExpanded", 
    "start", 
    "stop", 
    "updateSearchFlags"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### gui.game_control.platoon_controller._FilterExpander._FilterExpander__extendCurrentTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller._FilterExpander", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller._FilterExpander._FilterExpander__getExtendDelaysByTiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller._FilterExpander", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller._FilterExpander._FilterExpander__getNextDelayByTier

- Kind: method
- Signature: (self, delayListByTiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller._FilterExpander", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayListByTiers"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller._FilterExpander._FilterExpander__refreshCurrentlySearchedTiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller._FilterExpander", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller._FilterExpander.getExpandedFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller._FilterExpander", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller._FilterExpander.isExpanded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller._FilterExpander", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller._FilterExpander.start

- Kind: method
- Signature: (self, userSearchFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller._FilterExpander", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userSearchFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller._FilterExpander.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller._FilterExpander", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller._FilterExpander.updateSearchFlags

- Kind: method
- Signature: (self, newFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller._FilterExpander", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller._MAX_SLOT_COUNT_FOR_PLAYER_RESORTING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.platoon_controller._MIN_PERF_PRESET_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.platoon_controller._logger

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

### gui.game_control.platoon_controller._unitMembersDisplayOrder

- Kind: function
- Signature: (slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/platoon_controller.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.buildCurrentLayouts

- Kind: function
- Signature: (prbType=default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/gui/impl/lobby/platoon/platoon_config.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.collectReadyVehicleChekers

- Kind: function
- Signature: (queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "queueType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.collectUnitMembersOrderKey

- Kind: function
- Signature: (queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "queueType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.convertTierFilterToList

- Kind: function
- Signature: (tierFilter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tierFilter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/platoon_helpers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.extendTiersFilter

- Kind: function
- Signature: (filterFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "filterFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitBase.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.g_currentVehicle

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

### gui.game_control.platoon_controller.makeVehicleVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehicle", 
      "levelsRange", 
      "vehicleTypes", 
      "isCurrentPlayer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/vo_converters.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.platoon_controller.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### gui.game_control.platoon_controller.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.platoon_controller.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.range"
}

### gui.game_control.platoon_controller.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.range"
}

### gui.game_control.platoon_controller.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.range"
}

### gui.game_control.platoon_controller.toRomanRangeString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "sequence", 
      "step", 
      "itemDelimiter", 
      "rangeDelimiter"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "1", 
      ", ", 
      "-"
    ], 
    "filename": "scripts/client/gui/shared/formatters/ranges.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.platoon_controller.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.platoon_controller.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — DECLARES_METHOD → gui.game_control.platoon_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.AutoSearchUnitCtx — DECLARES_METHOD → gui.game_control.platoon_controller.AutoSearchUnitCtx.getAction (Runtime class dictionary)
- gui.game_control.platoon_controller.AutoSearchUnitCtx — DECLARES_METHOD → gui.game_control.platoon_controller.AutoSearchUnitCtx.getActionName (Runtime class dictionary)
- gui.game_control.platoon_controller.AutoSearchUnitCtx — DECLARES_METHOD → gui.game_control.platoon_controller.AutoSearchUnitCtx.getRequestType (Runtime class dictionary)
- gui.game_control.platoon_controller.AutoSearchUnitCtx — DECLARES_METHOD → gui.game_control.platoon_controller.AutoSearchUnitCtx.getVehTypes (Runtime class dictionary)
- gui.game_control.platoon_controller.AutoSearchUnitCtx — DECLARES_METHOD → gui.game_control.platoon_controller.AutoSearchUnitCtx.isRequestToStart (Runtime class dictionary)
- gui.game_control.platoon_controller.AutoSearchUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.game_control.platoon_controller.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.CallbackDelayer — DECLARES_METHOD → gui.game_control.platoon_controller.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.game_control.platoon_controller.CallbackDelayer — DECLARES_METHOD → gui.game_control.platoon_controller.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.game_control.platoon_controller.CallbackDelayer — DECLARES_METHOD → gui.game_control.platoon_controller.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.game_control.platoon_controller.CallbackDelayer — DECLARES_METHOD → gui.game_control.platoon_controller.CallbackDelayer.destroy (Runtime class dictionary)
- gui.game_control.platoon_controller.CallbackDelayer — DECLARES_METHOD → gui.game_control.platoon_controller.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.game_control.platoon_controller.CallbackDelayer — DECLARES_METHOD → gui.game_control.platoon_controller.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.game_control.platoon_controller.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.game_control.platoon_controller.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.platoon_controller.EPlatoonButtonState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.platoon_controller.EPlatoonLayout — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.platoon_controller.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.platoon_controller.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.platoon_controller.GuiSettingsBehavior — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.platoon_controller.HARDWARE_SCORE_PARAMS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.activateCamera (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.cameraExists (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.moveCamera (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.setMinDist (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.switchToTank (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.tick (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — DECLARES_METHOD → gui.game_control.platoon_controller.HangarCameraSystem.update (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem — INHERITS → CGF.System (Runtime class __bases__)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.clear (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.fini (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getActions (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getCompensation (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getEvents (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getGroups (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getItemAction (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getRentAction (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.init (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.start (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.stop (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IEventsCache.update (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.platoon_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.platoon_controller.IEventsCache.isStarted (Runtime property descriptor)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.platoon_controller.IEventsCache.prefetcher (Runtime property descriptor)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.platoon_controller.IEventsCache.questsProgress (Runtime property descriptor)
- gui.game_control.platoon_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.platoon_controller.IEventsCache.waitForSync (Runtime property descriptor)
- gui.game_control.platoon_controller.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.platoon_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.platoon_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.platoon_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.platoon_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.platoon_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.platoon_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.platoon_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.platoon_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.platoon_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.platoon_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.platoon_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.platoon_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.platoon_controller.IGuiLoader — DECLARES_METHOD → gui.game_control.platoon_controller.IGuiLoader.fini (Runtime class dictionary)
- gui.game_control.platoon_controller.IGuiLoader — DECLARES_METHOD → gui.game_control.platoon_controller.IGuiLoader.init (Runtime class dictionary)
- gui.game_control.platoon_controller.IGuiLoader — DECLARES_PROPERTY → gui.game_control.platoon_controller.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.game_control.platoon_controller.IGuiLoader — DECLARES_PROPERTY → gui.game_control.platoon_controller.IGuiLoader.formatters (Runtime property descriptor)
- gui.game_control.platoon_controller.IGuiLoader — DECLARES_PROPERTY → gui.game_control.platoon_controller.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.game_control.platoon_controller.IGuiLoader — DECLARES_PROPERTY → gui.game_control.platoon_controller.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.game_control.platoon_controller.IGuiLoader — DECLARES_PROPERTY → gui.game_control.platoon_controller.IGuiLoader.scale (Runtime property descriptor)
- gui.game_control.platoon_controller.IGuiLoader — DECLARES_PROPERTY → gui.game_control.platoon_controller.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.game_control.platoon_controller.IGuiLoader — DECLARES_PROPERTY → gui.game_control.platoon_controller.IGuiLoader.tutorial (Runtime property descriptor)
- gui.game_control.platoon_controller.IGuiLoader — DECLARES_PROPERTY → gui.game_control.platoon_controller.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.game_control.platoon_controller.IGuiLoader — DECLARES_PROPERTY → gui.game_control.platoon_controller.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.game_control.platoon_controller.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.IHangarGuiController — DECLARES_PROPERTY → gui.game_control.platoon_controller.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarGuiController — DECLARES_PROPERTY → gui.game_control.platoon_controller.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarGuiController — DECLARES_PROPERTY → gui.game_control.platoon_controller.IHangarGuiController.sfController (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarGuiController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.platoon_controller.IHangarSpace.destroy (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.platoon_controller.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.platoon_controller.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.platoon_controller.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.platoon_controller.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.platoon_controller.IHangarSpace.init (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.platoon_controller.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.platoon_controller.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.platoon_controller.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.platoon_controller.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.platoon_controller.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.platoon_controller.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.platoon_controller.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.platoon_controller.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.platoon_controller.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.platoon_controller.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.platoon_controller.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.platoon_controller.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.platoon_controller.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.platoon_controller.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.platoon_controller.IHangarSpace.inited (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.platoon_controller.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.platoon_controller.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.platoon_controller.IHangarSpace.isPremium (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.platoon_controller.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.platoon_controller.IHangarSpace.space (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.platoon_controller.IHangarSpace.spaceID (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.platoon_controller.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.platoon_controller.IHangarSpace.spacePath (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.platoon_controller.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.platoon_controller.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.IItemsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.platoon_controller.IItemsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.platoon_controller.IItemsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.platoon_controller.IItemsCache — DECLARES_METHOD → gui.game_control.platoon_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.platoon_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.platoon_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.platoon_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.platoon_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.platoon_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.platoon_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.platoon_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.platoon_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.platoon_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.platoon_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.platoon_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.platoon_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.startSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.platoon_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.platoon_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.platoon_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.platoon_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.platoon_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.platoon_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.platoon_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.platoon_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.platoon_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.platoon_controller.ISettingsCore.init (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.platoon_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.platoon_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.platoon_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.platoon_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.platoon_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.platoon_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_PROPERTY → gui.game_control.platoon_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_PROPERTY → gui.game_control.platoon_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_PROPERTY → gui.game_control.platoon_controller.ISettingsCore.options (Runtime property descriptor)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_PROPERTY → gui.game_control.platoon_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.game_control.platoon_controller.ISettingsCore — DECLARES_PROPERTY → gui.game_control.platoon_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.game_control.platoon_controller.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.LeavePrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.OnceOnlyHints — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.platoon_controller.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.PREBATTLE_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__addPlayerJoinNotification (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__addPlayerNotification (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__cacheAvailableVehicles (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__calculateDropdownMove (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__checkForSettingsModification (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__checkOtherPlatoonMembersReady (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__clearPlatoonTankInfo (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__closeSendInviteView (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__destroy (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__doSelect (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__fireOnAutoSearchCooldownChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__getFilters (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__getNotReadyPlayersCount (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__getPlayerCount (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__getPlayers (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__getSearchFlagByDBID (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__getView (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__hasEnoughSlots (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__isViewProperPrbType (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__jumpToBattleMode (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__onAppResolutionChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__onChannelControllerInited (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__onHangarSpaceCreate (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__onSettingsApplied (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__onSettingsChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__onUnitPlayersListChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__onVehicleStateChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__platoonTankDestroyed (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__platoonTankLoaded (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__removeAccFromPositions (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__shouldChangeToRandomAndShowWindow (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__showWindow (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__startAutoSearchCallback (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__startListening (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__stopListening (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__unitMgrOnUnitJoined (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__unitMgrOnUnitLeft (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__updateDisplaySlotsIndices (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__updateDisplaySlotsIndicesFor2Players (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__updateDisplaySlotsIndicesForPlayers (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__updateExpanderSearchFlags (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__updatePlatoonTankInfo (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__updateUserSearchFlagsOnAvailableTiers (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController._PlatoonController__validateSystemReq (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.canStartSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.cancelSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.createPlatoon (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.destroyUI (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.getChannelController (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.getFunctionalState (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.getPermissions (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.getPlatoonStateForSquadVO (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.getPopoverParams (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.getPrbEntity (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.getQueueType (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.getSquadManStates (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.hsSpaceDestroy (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.isInCoolDown (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.isInPlatoon (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.isInQueue (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.isInSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.leavePlatoon (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.onLobbyInited (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.onUnitFlagsChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.onUnitMembersListChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.onUnitPlayerAdded (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.onUnitPlayerBecomeCreator (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.onUnitPlayerRemoved (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.onUnitRosterChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.onUnitVehiclesChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.setPopoverParams (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.startSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.platoon_controller.PlatoonController — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.game_control.platoon_controller.PlatoonController — INHERITS → skeletons.gui.game_control.IPlatoonController (Runtime class __bases__)
- gui.game_control.platoon_controller.PlatoonTankInfo — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonTankInfo._asdict (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTankInfo — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonTankInfo._make (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTankInfo — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonTankInfo._replace (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTankInfo — DECLARES_PROPERTY → gui.game_control.platoon_controller.PlatoonTankInfo.canDisplayModel (Runtime property descriptor)
- gui.game_control.platoon_controller.PlatoonTankInfo — DECLARES_PROPERTY → gui.game_control.platoon_controller.PlatoonTankInfo.clanDBID (Runtime property descriptor)
- gui.game_control.platoon_controller.PlatoonTankInfo — DECLARES_PROPERTY → gui.game_control.platoon_controller.PlatoonTankInfo.marksOnGun (Runtime property descriptor)
- gui.game_control.platoon_controller.PlatoonTankInfo — DECLARES_PROPERTY → gui.game_control.platoon_controller.PlatoonTankInfo.playerName (Runtime property descriptor)
- gui.game_control.platoon_controller.PlatoonTankInfo — DECLARES_PROPERTY → gui.game_control.platoon_controller.PlatoonTankInfo.seasonType (Runtime property descriptor)
- gui.game_control.platoon_controller.PlatoonTankInfo — DECLARES_PROPERTY → gui.game_control.platoon_controller.PlatoonTankInfo.stFrags (Runtime property descriptor)
- gui.game_control.platoon_controller.PlatoonTankInfo — DECLARES_PROPERTY → gui.game_control.platoon_controller.PlatoonTankInfo.vehCompDescr (Runtime property descriptor)
- gui.game_control.platoon_controller.PlatoonTankInfo — DECLARES_PROPERTY → gui.game_control.platoon_controller.PlatoonTankInfo.vehOutfitCD (Runtime property descriptor)
- gui.game_control.platoon_controller.PlatoonTankInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.platoon_controller.PlatoonTank — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonTank._PlatoonTank__getVehicleDescriptorByIntCD (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonTank._PlatoonTank__onPlatoonTankRemove (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonTank._createAppearance (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonTank._onVehicleDestroy (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonTank._onVehicleLoaded (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonTank._setVisible (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonTank._updatePlatoonTank (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonTank.getStFrags (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonTank.onEnterWorld (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonTank.onLeaveWorld (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonTank.onMouseClick (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonTank.recreateVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank — DECLARES_METHOD → gui.game_control.platoon_controller.PlatoonTank.setEnable (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank — INHERITS → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle (Runtime class __bases__)
- gui.game_control.platoon_controller.PopoverParams — DECLARES_METHOD → gui.game_control.platoon_controller.PopoverParams._asdict (Runtime class dictionary)
- gui.game_control.platoon_controller.PopoverParams — DECLARES_METHOD → gui.game_control.platoon_controller.PopoverParams._make (Runtime class dictionary)
- gui.game_control.platoon_controller.PopoverParams — DECLARES_METHOD → gui.game_control.platoon_controller.PopoverParams._replace (Runtime class dictionary)
- gui.game_control.platoon_controller.PopoverParams — DECLARES_PROPERTY → gui.game_control.platoon_controller.PopoverParams.bbox (Runtime property descriptor)
- gui.game_control.platoon_controller.PopoverParams — DECLARES_PROPERTY → gui.game_control.platoon_controller.PopoverParams.direction (Runtime property descriptor)
- gui.game_control.platoon_controller.PopoverParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.platoon_controller.Position — DECLARES_METHOD → gui.game_control.platoon_controller.Position._asdict (Runtime class dictionary)
- gui.game_control.platoon_controller.Position — DECLARES_METHOD → gui.game_control.platoon_controller.Position._make (Runtime class dictionary)
- gui.game_control.platoon_controller.Position — DECLARES_METHOD → gui.game_control.platoon_controller.Position._replace (Runtime class dictionary)
- gui.game_control.platoon_controller.Position — DECLARES_PROPERTY → gui.game_control.platoon_controller.Position.x (Runtime property descriptor)
- gui.game_control.platoon_controller.Position — DECLARES_PROPERTY → gui.game_control.platoon_controller.Position.y (Runtime property descriptor)
- gui.game_control.platoon_controller.Position — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.platoon_controller.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.PrbEntityInfo — DECLARES_METHOD → gui.game_control.platoon_controller.PrbEntityInfo._asdict (Runtime class dictionary)
- gui.game_control.platoon_controller.PrbEntityInfo — DECLARES_METHOD → gui.game_control.platoon_controller.PrbEntityInfo._make (Runtime class dictionary)
- gui.game_control.platoon_controller.PrbEntityInfo — DECLARES_METHOD → gui.game_control.platoon_controller.PrbEntityInfo._replace (Runtime class dictionary)
- gui.game_control.platoon_controller.PrbEntityInfo — DECLARES_PROPERTY → gui.game_control.platoon_controller.PrbEntityInfo.prebattleType (Runtime property descriptor)
- gui.game_control.platoon_controller.PrbEntityInfo — DECLARES_PROPERTY → gui.game_control.platoon_controller.PrbEntityInfo.queueType (Runtime property descriptor)
- gui.game_control.platoon_controller.PrbEntityInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.platoon_controller.REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.SETTINGS_SECTIONS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.platoon_controller.SquadInfo — DECLARES_METHOD → gui.game_control.platoon_controller.SquadInfo._asdict (Runtime class dictionary)
- gui.game_control.platoon_controller.SquadInfo — DECLARES_METHOD → gui.game_control.platoon_controller.SquadInfo._make (Runtime class dictionary)
- gui.game_control.platoon_controller.SquadInfo — DECLARES_METHOD → gui.game_control.platoon_controller.SquadInfo._replace (Runtime class dictionary)
- gui.game_control.platoon_controller.SquadInfo — DECLARES_PROPERTY → gui.game_control.platoon_controller.SquadInfo.commanderIndex (Runtime property descriptor)
- gui.game_control.platoon_controller.SquadInfo — DECLARES_PROPERTY → gui.game_control.platoon_controller.SquadInfo.platoonState (Runtime property descriptor)
- gui.game_control.platoon_controller.SquadInfo — DECLARES_PROPERTY → gui.game_control.platoon_controller.SquadInfo.squadManStates (Runtime property descriptor)
- gui.game_control.platoon_controller.SquadInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.platoon_controller.SquadManStates — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.platoon_controller.UnitAssemblerSearchFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._addClientUnitListeners (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._assign (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._buildPermissions (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._clearVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._createActionsHandler (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._createActionsValidator (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._createCooldownManager (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._createRequestProcessor (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._createRosterSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._createVehicelsWatcher (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._doStartBattleRequest (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._doStopBattleRequest (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._getRequestHandlers (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._getRequestProcessor (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._getTimeLeftInIdle (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._isInCoolDown (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._reassign (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._removeClientUnitListeners (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._resetPlayerReadiness (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._setReady (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._setVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._switchActionsValidator (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._switchRosterSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity._unassign (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.addListener (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.assign (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.changeComment (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.changeDivision (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.changeOpened (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.closeSlot (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.doAction (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.doAutoSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.doBattleQueue (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.doLeadershipNotificationShown (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.exitFromQueue (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.fini (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.getCandidates (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.getCensoredComment (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.getComment (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.getCooldownTime (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.getExtra (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.getFlags (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.getID (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.getMembers (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.getPermissions (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.getPlayerInfo (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.getPlayers (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.getReadyStates (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.getRoster (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.getRosterType (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.getShowLeadershipNotification (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.getSlotState (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.getStats (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.getUnit (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.getVehiclesInfo (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.giveLeadership (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.hasLockedState (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.init (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.initEvents (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.invite (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.isDynamic (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.isInQueue (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.isPlayerJoined (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.isVehiclesReadyToBattle (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.kick (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.leave (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.lock (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.rejoin (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.resetPlayerReadiness (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.resetPlayerState (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.restore (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.setPlayerReady (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.setReserve (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.setRostersSlots (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.setVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.setVehicleList (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.showGUI (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.togglePlayerReadyAction (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.unit_onUnitFlagsChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.unit_onUnitMembersListChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayerAdded (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayersListChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.unit_onUnitReadyMaskChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.unit_onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.unit_onUnitSettingChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.unit_onUnitSizeChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — DECLARES_METHOD → gui.game_control.platoon_controller.UnitEntity.validateLevels (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity — INHERITS → gui.prb_control.entities.base.unit.entity._UnitEntity (Runtime class __bases__)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.canAssignToSlot (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.canChangeClosedSlots (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.canChangeComment (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.canChangeConsumables (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.canChangeLeadership (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.canChangeRosters (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.canChangeUnitState (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.canChangeVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.canCreateSquad (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.canKick (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.canLead (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.canReassignToSlot (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.canSendInvite (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.canSetReady (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.canSetVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.canStartAutoSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.canStartBattleQueue (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.canStealLeadership (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.canStopAutoSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.canStopBattleQueue (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — DECLARES_METHOD → gui.game_control.platoon_controller.UnitPermissions.isCommander (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions — INHERITS → gui.prb_control.entities.base.unit.permissions.IUnitPermissions (Runtime class __bases__)
- gui.game_control.platoon_controller._FilterExpander — DECLARES_METHOD → gui.game_control.platoon_controller._FilterExpander._FilterExpander__extendCurrentTierFilter (Runtime class dictionary)
- gui.game_control.platoon_controller._FilterExpander — DECLARES_METHOD → gui.game_control.platoon_controller._FilterExpander._FilterExpander__getExtendDelaysByTiers (Runtime class dictionary)
- gui.game_control.platoon_controller._FilterExpander — DECLARES_METHOD → gui.game_control.platoon_controller._FilterExpander._FilterExpander__getNextDelayByTier (Runtime class dictionary)
- gui.game_control.platoon_controller._FilterExpander — DECLARES_METHOD → gui.game_control.platoon_controller._FilterExpander._FilterExpander__refreshCurrentlySearchedTiers (Runtime class dictionary)
- gui.game_control.platoon_controller._FilterExpander — DECLARES_METHOD → gui.game_control.platoon_controller._FilterExpander.getExpandedFilter (Runtime class dictionary)
- gui.game_control.platoon_controller._FilterExpander — DECLARES_METHOD → gui.game_control.platoon_controller._FilterExpander.isExpanded (Runtime class dictionary)
- gui.game_control.platoon_controller._FilterExpander — DECLARES_METHOD → gui.game_control.platoon_controller._FilterExpander.start (Runtime class dictionary)
- gui.game_control.platoon_controller._FilterExpander — DECLARES_METHOD → gui.game_control.platoon_controller._FilterExpander.stop (Runtime class dictionary)
- gui.game_control.platoon_controller._FilterExpander — DECLARES_METHOD → gui.game_control.platoon_controller._FilterExpander.updateSearchFlags (Runtime class dictionary)
- gui.game_control.platoon_controller._FilterExpander — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.game_control.platoon_controller.range — DECLARES_METHOD → gui.game_control.platoon_controller.range._newrange__getitem_slice (Runtime class dictionary)
- gui.game_control.platoon_controller.range — DECLARES_METHOD → gui.game_control.platoon_controller.range.count (Runtime class dictionary)
- gui.game_control.platoon_controller.range — DECLARES_METHOD → gui.game_control.platoon_controller.range.index (Runtime class dictionary)
- gui.game_control.platoon_controller.range — DECLARES_PROPERTY → gui.game_control.platoon_controller.range.start (Runtime property descriptor)
- gui.game_control.platoon_controller.range — DECLARES_PROPERTY → gui.game_control.platoon_controller.range.step (Runtime property descriptor)
- gui.game_control.platoon_controller.range — DECLARES_PROPERTY → gui.game_control.platoon_controller.range.stop (Runtime property descriptor)
- gui.game_control.platoon_controller.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.game_control.platoon_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.platoon_controller — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.game_control.platoon_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.platoon_controller — IMPORTS → CGF (Runtime module namespace reference)
- gui.game_control.platoon_controller — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.platoon_controller — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.game_control.platoon_controller — IMPORTS → VOIP (Runtime module namespace reference)
- gui.game_control.platoon_controller — IMPORTS → gui.Scaleform.daapi.view.lobby.rally.vo_converters (Runtime module namespace reference)
- gui.game_control.platoon_controller — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.game_control.platoon_controller — IMPORTS → gui.prb_control.formatters.messages (Runtime module namespace reference)
- gui.game_control.platoon_controller — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.game_control.platoon_controller — IMPORTS → gui.prb_control.settings (Runtime module namespace reference)
- gui.game_control.platoon_controller — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.game_control.platoon_controller — IMPORTS → gui.shared.utils.functions (Runtime module namespace reference)
- gui.game_control.platoon_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.platoon_controller — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.platoon_controller — IMPORTS → messenger.MessengerEntry (Runtime module namespace reference)
- gui.game_control.platoon_controller — IMPORTS → messenger.ext.channel_num_gen (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:42Z | runtime_introspection | Read-only REPL inventory: 676 symbols and 675 relationships.
