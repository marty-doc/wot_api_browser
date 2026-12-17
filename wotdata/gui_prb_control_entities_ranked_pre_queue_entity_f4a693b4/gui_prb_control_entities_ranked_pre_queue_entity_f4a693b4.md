# gui.prb_control.entities.ranked.pre_queue.entity runtime API

- Module: gui.prb_control.entities.ranked.pre_queue.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:37Z
- Symbols: 239
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.ranked.pre_queue.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AccountSettings", 
    "BigWorld", 
    "FUNCTIONAL_FLAG", 
    "GUI_START_BEHAVIOR", 
    "IRankedBattlesController", 
    "ISettingsCore", 
    "PREBATTLE_ACTION_NAME", 
    "PeriodicEntryPoint", 
    "PreQueueEntity", 
    "PreQueueSubscriber", 
    "QUEUE_TYPE", 
    "R", 
    "RankedActionsValidator", 
    "RankedEntity", 
    "RankedEntryPoint", 
    "RankedPermissions", 
    "RankedQueueCtx", 
    "RankedScheduler", 
    "RankedVehiclesWatcher", 
    "SelectResult", 
    "SoftException", 
    "_logger", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "logging", 
    "prequeue_storage_getter", 
    "vehicleAmmoCheck"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings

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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.entity.GUI_START_BEHAVIOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankChangeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftRequiredBorder", 
      "rightRequiredBorder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "currentProgress", 
      "lastProgress", 
      "maxProgress", 
      "shields", 
      "lastShields", 
      "isBonusBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLoser"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLoser", 
      "stepDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rankedInfo", 
      "questsProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore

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

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.PREBATTLE_ACTION_NAME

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

### gui.prb_control.entities.ranked.pre_queue.entity.PeriodicEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_RES_ROOT", 
    "_controller", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.entity.PeriodicEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PeriodicEntryPoint", 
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
    "filename": "scripts/client/gui/periodic_battles/prb_control/entity.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "_validateParentControl", 
    "dequeue", 
    "doAction", 
    "exitFromQueue", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "getQueueType", 
    "getRequestCtx", 
    "hasLockedState", 
    "init", 
    "isInQueue", 
    "leave", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "queue", 
    "request", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity", 
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._validateParentControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.dequeue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pID"
    ], 
    "code_flags": 75, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.getRequestCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onEnqueueError

- Kind: method
- Signature: (self, queueType, errorCode, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "queueType", 
      "errorCode"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.queue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueSubscriber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueSubscriber.subscribe

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueSubscriber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueSubscriber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.QUEUE_TYPE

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

### gui.prb_control.entities.ranked.pre_queue.entity.RankedActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/actions_validator.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/actions_validator.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_RankedEntity__processWelcome", 
    "_RankedEntity__rankedController", 
    "_RankedEntity__settingsCore", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "fini", 
    "getPermissions", 
    "init", 
    "invalidate", 
    "leave", 
    "queue"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._RankedEntity__processWelcome

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/entity.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/entity.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/entity.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/entity.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/entity.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/entity.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/entity.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/entity.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/entity.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/entity.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pID"
    ], 
    "code_flags": 75, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/entity.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/entity.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/entity.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/entity.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.queue

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_RES_ROOT", 
    "_controller"
  ], 
  "bases": [
    "gui.periodic_battles.prb_control.entity.PeriodicEntryPoint"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/permissions.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedQueueCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getVehicleInventoryID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedQueueCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedQueueCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/ctx.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_RankedScheduler__rankedController", 
    "_getController", 
    "_getResRoot"
  ], 
  "bases": [
    "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedScheduler._getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/scheduler.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedScheduler._getResRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/scheduler.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_RankedVehiclesWatcher__itemsCache", 
    "_RankedVehiclesWatcher__lobbyContext", 
    "_RankedVehiclesWatcher__onServerSettingsChanged", 
    "_getForbiddenVehicleClasses", 
    "_getForbiddenVehicleTypes", 
    "_getUnsuitableVehicles", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher._RankedVehiclesWatcher__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher._getForbiddenVehicleClasses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/vehicles_watcher.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher._getForbiddenVehicleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/vehicles_watcher.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onClear"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/vehicles_watcher.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/vehicles_watcher.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/vehicles_watcher.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.entity.SelectResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SelectResult(isProcessed, newEntry)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.entity.SelectResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.SelectResult", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.SelectResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SelectResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.SelectResult", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.SelectResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SelectResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.SelectResult", 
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

### gui.prb_control.entities.ranked.pre_queue.entity.SelectResult.isProcessed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.SelectResult"
}

### gui.prb_control.entities.ranked.pre_queue.entity.SelectResult.newEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.SelectResult"
}

### gui.prb_control.entities.ranked.pre_queue.entity.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.entity._logger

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

### gui.prb_control.entities.ranked.pre_queue.entity.g_currentVehicle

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

### gui.prb_control.entities.ranked.pre_queue.entity.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### gui.prb_control.entities.ranked.pre_queue.entity.prequeue_storage_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.entity.vehicleAmmoCheck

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
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/__init__.py", 
    "first_line": 7, 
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

- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._getValue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._readSection (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._readUserSection (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._setValue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.clearCache (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.convert (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getCounters (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getFavorites (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getFilter (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getManualData (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getNotifications (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.rebindKey (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setCounters (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setFavorites (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setFilter (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setManualData (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setNotifications (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.applySetting (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.applySettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.clear (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.fini (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.getSetting (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.init (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.packSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_PROPERTY → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_PROPERTY → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.isReady (Runtime property descriptor)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_PROPERTY → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.options (Runtime property descriptor)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_PROPERTY → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — DECLARES_PROPERTY → gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.storages (Runtime property descriptor)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.PeriodicEntryPoint — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PeriodicEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PeriodicEntryPoint — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity — INHERITS → gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueSubscriber — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueSubscriber — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedActionsValidator — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedActionsValidator — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedActionsValidator — INHERITS → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._RankedEntity__processWelcome (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._doQueue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.init (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.invalidate (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.queue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntryPoint — INHERITS → gui.periodic_battles.prb_control.entity.PeriodicEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedPermissions — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedPermissions — INHERITS → gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedQueueCtx — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedQueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedScheduler._getController (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedScheduler._getResRoot (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedScheduler — INHERITS → gui.periodic_battles.prb_control.scheduler.PeriodicScheduler (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher._RankedVehiclesWatcher__onServerSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher._getForbiddenVehicleClasses (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher._getForbiddenVehicleTypes (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher.start (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.SelectResult._make (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.entity.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.SelectResult — DECLARES_PROPERTY → gui.prb_control.entities.ranked.pre_queue.entity.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.entities.ranked.pre_queue.entity.SelectResult — DECLARES_PROPERTY → gui.prb_control.entities.ranked.pre_queue.entity.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.entities.ranked.pre_queue.entity.SelectResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.prequeue_storage_getter — INHERITS → gui.prb_control.storages.storage_getter (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.prb_control.entities.ranked.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.ranked.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.ranked.pre_queue.entity — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.prb_control.entities.ranked.pre_queue.entity — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.ranked.pre_queue.entity — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:37Z | runtime_introspection | Read-only REPL inventory: 239 symbols and 240 relationships.
