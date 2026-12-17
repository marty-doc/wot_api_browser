# gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers runtime API

- Module: gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:36:08Z
- Symbols: 217
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AccountSettings", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILobbyContext", 
    "IVehicleComparisonBasket", 
    "ItemsActionsFactory", 
    "MENU", 
    "NATION_CHANGE_VIEWED", 
    "PostProgressionContextMenuHandler", 
    "SimpleVehicleCMHandler", 
    "VEHICLE", 
    "absolute_import", 
    "canBuyGoldForVehicleThroughWeb", 
    "dependency", 
    "isAvailableForPurchase", 
    "shared_events", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace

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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.addVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCompactDesr", 
      "initParameters"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.addVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.applyNewParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "index", 
      "vehicle", 
      "crewLvl", 
      "crewSkills", 
      "selectedShellIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "getter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.isReadyToAdd

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.maxVehiclesToCompare

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.removeAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2533, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.NATION_CHANGE_VIEWED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_PostProgressionContextMenuHandler__addBuyOption", 
    "_PostProgressionContextMenuHandler__addCompareOption", 
    "_PostProgressionContextMenuHandler__addNationChangeOption", 
    "_PostProgressionContextMenuHandler__addSelectOption", 
    "_PostProgressionContextMenuHandler__addSellOption", 
    "_PostProgressionContextMenuHandler__addSeparator", 
    "_PostProgressionContextMenuHandler__addStatsOption", 
    "_PostProgressionContextMenuHandler__cmpBasket", 
    "_PostProgressionContextMenuHandler__hangarSpace", 
    "_PostProgressionContextMenuHandler__isCollectibleVehicleEnabled", 
    "_PostProgressionContextMenuHandler__itemsCache", 
    "_PostProgressionContextMenuHandler__lobbyContext", 
    "_PostProgressionContextMenuHandler__vehicleWasInBattle", 
    "_clearFlashValues", 
    "_generateOptions", 
    "_initFlashValues", 
    "buyVehicle", 
    "changeVehicleNation", 
    "compareVehicle", 
    "getVehCD", 
    "getVehInvID", 
    "selectVehicle"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addBuyOption

- Kind: method
- Signature: (self, options, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_cm_handlers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addCompareOption

- Kind: method
- Signature: (self, options, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_cm_handlers.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addNationChangeOption

- Kind: method
- Signature: (self, options, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_cm_handlers.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addSelectOption

- Kind: method
- Signature: (self, options, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_cm_handlers.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addSellOption

- Kind: method
- Signature: (self, options, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_cm_handlers.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addSeparator

- Kind: method
- Signature: (self, options, isPrevSeparator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "isPrevSeparator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_cm_handlers.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addStatsOption

- Kind: method
- Signature: (self, options, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_cm_handlers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__isCollectibleVehicleEnabled

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_cm_handlers.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__vehicleWasInBattle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_cm_handlers.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._clearFlashValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_cm_handlers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_cm_handlers.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_cm_handlers.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.buyVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_cm_handlers.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.changeVehicleNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_cm_handlers.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.compareVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_cm_handlers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.getVehCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_cm_handlers.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.getVehInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_cm_handlers.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.selectVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_cm_handlers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_generateOptions", 
    "buyVehicle", 
    "getVehCD", 
    "getVehInvID", 
    "itemsCache", 
    "sellVehicle", 
    "showVehicleInfo", 
    "showVehicleStats"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/hangar_cm_handlers.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.buyVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/hangar_cm_handlers.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.getVehCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/hangar_cm_handlers.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.getVehInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/hangar_cm_handlers.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.sellVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/hangar_cm_handlers.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.showVehicleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/hangar_cm_handlers.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.showVehicleStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/hangar_cm_handlers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.VEHICLE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BLUEPRINT", 
    "BUY", 
    "CHECK", 
    "COMPARE", 
    "CREATE_PLAYLIST", 
    "EXCHANGE", 
    "GO_TO_COLLECTION", 
    "INFO", 
    "MANAGE_PLAYLISTS", 
    "NATION_CHANGE", 
    "POST_PROGRESSION", 
    "PREVIEW", 
    "REMOVE", 
    "RENEW", 
    "RESEARCH", 
    "SELECT", 
    "SELL", 
    "STATS", 
    "TELECOM_RENT", 
    "UNCHECK", 
    "UNLOCK", 
    "VEH_SKILL_TREE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.canBuyGoldForVehicleThroughWeb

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.isAvailableForPurchase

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addBuyOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addCompareOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addNationChangeOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addSelectOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addSellOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addSeparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addStatsOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__isCollectibleVehicleEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__vehicleWasInBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._clearFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.buyVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.changeVehicleNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.compareVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.getVehCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.getVehInvID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.selectVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.buyVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.getVehCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.getVehInvID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.sellVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.showVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.showVehicleStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler — INHERITS → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.VEHICLE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:36:08Z | runtime_introspection | Read-only REPL inventory: 217 symbols and 218 relationships.
