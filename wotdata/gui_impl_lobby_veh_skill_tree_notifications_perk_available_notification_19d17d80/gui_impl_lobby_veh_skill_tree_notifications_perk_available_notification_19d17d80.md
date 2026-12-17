# gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification runtime API

- Module: gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:41Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AccountSettings", 
    "FUNCTIONAL_FLAG", 
    "IGlobalListener", 
    "IItemsCache", 
    "NotificationBase", 
    "PerkAvailableNotification", 
    "PerkAvailableViewModel", 
    "TRAINING_FLAGS", 
    "VEH_SKILL_TREE_POPUP_SHOWN", 
    "dependency", 
    "fillVehicleModel", 
    "showVehicleHubVehSkillTree"
  ]
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings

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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.FUNCTIONAL_FLAG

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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener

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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache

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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache"
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache"
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache", 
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

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache"
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_NotificationBase__updatePrebattleControls", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_closeNotificationCenter", 
    "_finalize", 
    "_getEvents", 
    "_getPayload", 
    "_isPopUp", 
    "_linkageData", 
    "_onLoading", 
    "_update", 
    "linkageData"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._NotificationBase__updatePrebattleControls

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._closeNotificationCenter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._getPayload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase.linkageData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase"
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_PerkAvailableNotification__isButtonDisabled", 
    "_PerkAvailableNotification__itemsCache", 
    "_PerkAvailableNotification__onClose", 
    "_PerkAvailableNotification__onGoToProgression", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_update", 
    "onPrbEntitySwitched", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerStateChanged", 
    "viewModel"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
  ]
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._PerkAvailableNotification__isButtonDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._PerkAvailableNotification__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._PerkAvailableNotification__onGoToProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification.onUnitPlayerRemoved

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification"
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsDisabled", 
    "getVehicleType", 
    "onClose", 
    "onGoToProgression", 
    "setIsDisabled", 
    "vehicle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/notifications/perk_available_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/notifications/perk_available_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel.getVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/notifications/perk_available_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/notifications/perk_available_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel"
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.TRAINING_FLAGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.VEH_SKILL_TREE_POPUP_SHOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.fillVehicleModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "model", 
      "vehicleItem", 
      "tags"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/vehicle_model_helpers.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.showVehicleHubVehSkillTree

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

- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._canNavigate (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._finalize (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._getPayload (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase._update (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase — DECLARES_PROPERTY → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase.linkageData (Runtime property descriptor)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.NotificationBase — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._PerkAvailableNotification__isButtonDisabled (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._PerkAvailableNotification__onClose (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._PerkAvailableNotification__onGoToProgression (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._finalize (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification._update (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification.onUnitPlayerRemoved (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification — DECLARES_PROPERTY → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableNotification — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel — DECLARES_METHOD → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel — DECLARES_PROPERTY → gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel.vehicle (Runtime property descriptor)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification.PerkAvailableViewModel — INHERITS → gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- gui.impl.lobby.veh_skill_tree.notifications.perk_available_notification — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:41Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 105 relationships.
