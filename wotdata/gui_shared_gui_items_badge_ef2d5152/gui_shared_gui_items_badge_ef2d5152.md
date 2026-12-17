# gui.shared.gui_items.badge runtime API

- Module: gui.shared.gui_items.badge
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:56Z
- Symbols: 129
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.badge

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "AccountSettings", 
    "BADGE", 
    "BADGES_BLOCK", 
    "BADGES_ICONS", 
    "Badge", 
    "BadgeLayouts", 
    "BadgeTypes", 
    "CONST_CONTAINER", 
    "CUSTOM_LOGIC_KEY", 
    "GUIItem", 
    "IRTSBattlesController", 
    "LAST_BADGES_VISIT", 
    "R", 
    "RTSBadge", 
    "absolute_import", 
    "backport", 
    "cmp", 
    "dependency", 
    "getAwardBadgeIconPath", 
    "getBadgeHighlightIconPath", 
    "getBadgeIconPath", 
    "i18n", 
    "re", 
    "typing"
  ]
}

### gui.shared.gui_items.badge.AccountSettings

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

### gui.shared.gui_items.badge.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings", 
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

### gui.shared.gui_items.badge.BADGE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 551, 
  "attribute_names": [
    "ACCOUNTPOPOVER_BADGE_TOOLTIP_BODY", 
    "ACCOUNTPOPOVER_BADGE_TOOLTIP_HEADER", 
    "BADGESPAGE_ACCOUNTCOMPLETION_BUTTON_CONFIRMEMAIL", 
    "BADGESPAGE_ACCOUNTCOMPLETION_BUTTON_PROVIDEEMAIL", 
    "BADGESPAGE_ACCOUNTCOMPLETION_BUTTON_SERVICEUNAVAILABLE", 
    "BADGESPAGE_ACCOUNTCOMPLETION_BUTTON_STATUSUPDATE", 
    "BADGESPAGE_BODY_UNCOLLECTED_TITLE", 
    "BADGESPAGE_DUMMY_BUTTON_LABEL", 
    "BADGESPAGE_DUMMY_DESCR", 
    "BADGESPAGE_DUMMY_TITLE", 
    "BADGESPAGE_HEADER_BACKBTN_DESCRLABEL", 
    "BADGESPAGE_HEADER_BACKBTN_LABEL", 
    "BADGESPAGE_HEADER_DESCR", 
    "BADGESPAGE_HEADER_SUFFIXSETTING_LABEL", 
    "BADGE_0", 
    "BADGE_0_DESCR", 
    "BADGE_1", 
    "BADGE_10", 
    "BADGE_100", 
    "BADGE_100_DESCR", 
    "BADGE_101", 
    "BADGE_101_DESCR", 
    "BADGE_102", 
    "BADGE_102_DESCR", 
    "BADGE_102_DESCR_LONG", 
    "BADGE_103", 
    "BADGE_103_DESCR", 
    "BADGE_104", 
    "BADGE_104_DESCR", 
    "BADGE_105", 
    "BADGE_105_DESCR", 
    "BADGE_106", 
    "BADGE_106_DESCR", 
    "BADGE_107", 
    "BADGE_107_DESCR", 
    "BADGE_108", 
    "BADGE_108_DESCR", 
    "BADGE_109", 
    "BADGE_109_DESCR", 
    "BADGE_10_DESCR", 
    "BADGE_10_SHORT", 
    "BADGE_11", 
    "BADGE_110", 
    "BADGE_110_DESCR", 
    "BADGE_111", 
    "BADGE_111_DESCR", 
    "BADGE_112", 
    "BADGE_112_DESCR", 
    "BADGE_113", 
    "BADGE_113_DESCR", 
    "BADGE_114", 
    "BADGE_114_DESCR", 
    "BADGE_115", 
    "BADGE_115_DESCR", 
    "BADGE_116", 
    "BADGE_116_DESCR", 
    "BADGE_117", 
    "BADGE_117_DESCR", 
    "BADGE_118", 
    "BADGE_118_DESCR", 
    "BADGE_119", 
    "BADGE_119_DESCR", 
    "BADGE_11_DESCR", 
    "BADGE_11_SHORT", 
    "BADGE_12", 
    "BADGE_120", 
    "BADGE_120_DESCR", 
    "BADGE_121", 
    "BADGE_121_DESCR", 
    "BADGE_122", 
    "BADGE_122_DESCR", 
    "BADGE_123", 
    "BADGE_123_DESCR", 
    "BADGE_124", 
    "BADGE_124_DESCR", 
    "BADGE_125", 
    "BADGE_125_DESCR", 
    "BADGE_126", 
    "BADGE_126_DESCR", 
    "BADGE_127", 
    "BADGE_127_DESCR", 
    "BADGE_128", 
    "BADGE_128_DESCR", 
    "BADGE_129", 
    "BADGE_129_DESCR", 
    "BADGE_12_DESCR", 
    "BADGE_12_SHORT", 
    "BADGE_13", 
    "BADGE_130", 
    "BADGE_130_DESCR", 
    "BADGE_131", 
    "BADGE_131_DESCR", 
    "BADGE_132", 
    "BADGE_132_DESCR", 
    "BADGE_133", 
    "BADGE_133_DESCR", 
    "BADGE_134", 
    "BADGE_134_DESCR", 
    "BADGE_135", 
    "BADGE_135_DESCR", 
    "BADGE_136", 
    "BADGE_136_DESCR", 
    "BADGE_137", 
    "BADGE_137_DESCR", 
    "BADGE_138", 
    "BADGE_138_DESCR", 
    "BADGE_139", 
    "BADGE_139_DESCR", 
    "BADGE_13_DESCR", 
    "BADGE_13_SHORT", 
    "BADGE_14", 
    "BADGE_140", 
    "BADGE_140_DESCR", 
    "BADGE_141", 
    "BADGE_141_DESCR", 
    "BADGE_142", 
    "BADGE_142_DESCR", 
    "BADGE_143", 
    "BADGE_143_DESCR", 
    "BADGE_144", 
    "BADGE_144_DESCR", 
    "BADGE_145", 
    "BADGE_145_DESCR", 
    "BADGE_146", 
    "BADGE_146_DESCR", 
    "BADGE_147", 
    "BADGE_147_DESCR", 
    "BADGE_148", 
    "BADGE_148_DESCR", 
    "BADGE_149", 
    "BADGE_149_DESCR", 
    "BADGE_14_DESCR", 
    "BADGE_14_SHORT", 
    "BADGE_15", 
    "BADGE_150", 
    "BADGE_150_DESCR", 
    "BADGE_151", 
    "BADGE_151_DESCR", 
    "BADGE_152", 
    "BADGE_152_DESCR", 
    "BADGE_153", 
    "BADGE_153_DESCR", 
    "BADGE_154", 
    "BADGE_154_DESCR", 
    "BADGE_155", 
    "BADGE_155_DESCR", 
    "BADGE_156", 
    "BADGE_156_DESCR", 
    "BADGE_157", 
    "BADGE_157_DESCR", 
    "BADGE_158", 
    "BADGE_158_DESCR", 
    "BADGE_159", 
    "BADGE_159_DESCR", 
    "BADGE_15_DESCR", 
    "BADGE_15_SHORT", 
    "BADGE_16", 
    "BADGE_160", 
    "BADGE_160_DESCR", 
    "BADGE_161", 
    "BADGE_161_DESCR", 
    "BADGE_162", 
    "BADGE_162_DESCR", 
    "BADGE_163", 
    "BADGE_163_DESCR", 
    "BADGE_164", 
    "BADGE_164_DESCR", 
    "BADGE_165", 
    "BADGE_165_DESCR", 
    "BADGE_166", 
    "BADGE_166_DESCR", 
    "BADGE_167", 
    "BADGE_167_DESCR", 
    "BADGE_168", 
    "BADGE_168_DESCR", 
    "BADGE_169", 
    "BADGE_169_DESCR", 
    "BADGE_16_DESCR", 
    "BADGE_16_SHORT", 
    "BADGE_17", 
    "BADGE_170", 
    "BADGE_170_DESCR", 
    "BADGE_171", 
    "BADGE_171_DESCR", 
    "BADGE_172", 
    "BADGE_172_DESCR", 
    "BADGE_173", 
    "BADGE_173_DESCR", 
    "BADGE_174", 
    "BADGE_174_DESCR", 
    "BADGE_175", 
    "BADGE_175_DESCR", 
    "BADGE_176", 
    "BADGE_176_DESCR", 
    "BADGE_177", 
    "BADGE_177_DESCR", 
    "BADGE_178", 
    "BADGE_178_DESCR", 
    "BADGE_179", 
    "BADGE_179_DESCR", 
    "BADGE_17_DESCR", 
    "BADGE_17_SHORT", 
    "BADGE_18", 
    "BADGE_180", 
    "BADGE_180_DESCR", 
    "BADGE_181", 
    "BADGE_181_DESCR", 
    "BADGE_182", 
    "BADGE_182_DESCR", 
    "BADGE_183", 
    "BADGE_183_DESCR", 
    "BADGE_184", 
    "BADGE_184_DESCR", 
    "BADGE_185", 
    "BADGE_185_DESCR", 
    "BADGE_186", 
    "BADGE_186_DESCR", 
    "BADGE_187", 
    "BADGE_187_DESCR", 
    "BADGE_188", 
    "BADGE_188_DESCR", 
    "BADGE_189", 
    "BADGE_189_DESCR", 
    "BADGE_18_DESCR", 
    "BADGE_19", 
    "BADGE_190", 
    "BADGE_190_DESCR", 
    "BADGE_191", 
    "BADGE_191_DESCR", 
    "BADGE_192", 
    "BADGE_192_DESCR", 
    "BADGE_193", 
    "BADGE_193_DESCR", 
    "BADGE_194", 
    "BADGE_194_DESCR", 
    "BADGE_195", 
    "BADGE_195_DESCR", 
    "BADGE_196", 
    "BADGE_196_DESCR", 
    "BADGE_197", 
    "BADGE_197_DESCR", 
    "BADGE_198", 
    "BADGE_198_DESCR", 
    "BADGE_199", 
    "BADGE_199_DESCR", 
    "BADGE_19_DESCR", 
    "BADGE_1_DESCR", 
    "BADGE_2", 
    "BADGE_20", 
    "BADGE_200", 
    "BADGE_200_DESCR", 
    "BADGE_201", 
    "BADGE_201_DESCR", 
    "BADGE_202", 
    "BADGE_202_DESCR", 
    "BADGE_209", 
    "BADGE_209_DESCR", 
    "BADGE_20_DESCR", 
    "BADGE_21", 
    "BADGE_210", 
    "BADGE_210_DESCR", 
    "BADGE_211", 
    "BADGE_211_DESCR", 
    "BADGE_212", 
    "BADGE_212_DESCR", 
    "BADGE_213", 
    "BADGE_213_DESCR", 
    "BADGE_214", 
    "BADGE_214_DESCR", 
    "BADGE_215", 
    "BADGE_215_DESCR", 
    "BADGE_216", 
    "BADGE_216_DESCR", 
    "BADGE_217", 
    "BADGE_217_DESCR", 
    "BADGE_218", 
    "BADGE_218_DESCR", 
    "BADGE_219", 
    "BADGE_219_DESCR", 
    "BADGE_21_DESCR", 
    "BADGE_22", 
    "BADGE_220", 
    "BADGE_220_DESCR", 
    "BADGE_221", 
    "BADGE_221_DESCR", 
    "BADGE_222", 
    "BADGE_222_DESCR", 
    "BADGE_223", 
    "BADGE_223_DESCR", 
    "BADGE_224", 
    "BADGE_224_DESCR", 
    "BADGE_225", 
    "BADGE_225_DESCR", 
    "BADGE_226", 
    "BADGE_226_DESCR", 
    "BADGE_227", 
    "BADGE_227_DESCR", 
    "BADGE_228", 
    "BADGE_228_DESCR", 
    "BADGE_229"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.badge.BADGE.badgeDescriptor

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.BADGE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/BADGE.py", 
    "first_line": 1356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.BADGE.badgeName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.BADGE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/BADGE.py", 
    "first_line": 1336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.BADGE.getShortName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.BADGE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/BADGE.py", 
    "first_line": 1346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.BADGE.longBadgeDescriptor

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.BADGE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/BADGE.py", 
    "first_line": 1366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.BADGES_BLOCK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.badge.BADGES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "X110", 
    "X220", 
    "X24", 
    "X32", 
    "X320", 
    "X48", 
    "X80"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.gui_items.badge.Badge

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_Badge__checkLayout", 
    "_Badge__checkType", 
    "_Badge__getIconPath", 
    "_compare", 
    "achievedAt", 
    "badgeID", 
    "data", 
    "getAwardBadgeIcon", 
    "getBadgeClass", 
    "getBadgeIDFromIconPath", 
    "getBadgeVO", 
    "getBigIcon", 
    "getBigIconById", 
    "getDynamicContent", 
    "getHighlightIcon", 
    "getHugeIcon", 
    "getIconPostfix", 
    "getIconX110", 
    "getIconX320", 
    "getLongUserDescription", 
    "getName", 
    "getShortUserName", 
    "getSmallIcon", 
    "getSmallIconById", 
    "getSuffixSmallIcon", 
    "getSuffixSmallIconByID", 
    "getThumbnailIcon", 
    "getUserDescription", 
    "getUserName", 
    "getWeight", 
    "group", 
    "hasDynamicContent", 
    "isAchievable", 
    "isAchieved", 
    "isCollapsible", 
    "isNew", 
    "isObsolete", 
    "isPrefixLayout", 
    "isSelected", 
    "isSuffixLayout", 
    "isTemporary", 
    "isVisibleAsAchievable", 
    "showCongratsView"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.shared.gui_items.badge.Badge._Badge__checkLayout

- Kind: method
- Signature: (self, badgeLayout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "badgeLayout"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge._Badge__checkType

- Kind: method
- Signature: (self, badgeType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "badgeType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge._Badge__getIconPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "size", 
      "shortIconName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getAwardBadgeIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getBadgeClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getBadgeIDFromIconPath

- Kind: method
- Signature: (iconPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "iconPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getBadgeVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "size", 
      "extraData", 
      "shortIconName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getBigIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getBigIconById

- Kind: method
- Signature: (cls, badgeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "badgeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getDynamicContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getHighlightIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getHugeIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getIconPostfix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getIconX110

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getIconX320

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getLongUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getShortUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getSmallIconById

- Kind: method
- Signature: (cls, badgeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "badgeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getSuffixSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getSuffixSmallIconByID

- Kind: method
- Signature: (cls, badgeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "badgeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getThumbnailIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.getWeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.hasDynamicContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.isCollapsible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.isNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.isObsolete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.isPrefixLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.isSuffixLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.Badge.isVisibleAsAchievable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.BadgeLayouts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "PREFIX", 
    "SUFFIX"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.gui_items.badge.BadgeTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COLLAPSIBLE", 
    "OBSOLETE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.gui_items.badge.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.badge.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.CUSTOM_LOGIC_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.badge.GUIItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_compare", 
    "_intCD", 
    "_strCD", 
    "innationID", 
    "intCD", 
    "intCDO", 
    "itemTypeID", 
    "itemTypeName", 
    "itemsFactory", 
    "nationID", 
    "nationName", 
    "nationUserName", 
    "strCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.badge.GUIItem._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.GUIItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.GUIItem.innationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.badge.GUIItem"
}

### gui.shared.gui_items.badge.GUIItem.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.badge.GUIItem"
}

### gui.shared.gui_items.badge.GUIItem.intCDO

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.badge.GUIItem"
}

### gui.shared.gui_items.badge.GUIItem.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.badge.GUIItem"
}

### gui.shared.gui_items.badge.GUIItem.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.badge.GUIItem"
}

### gui.shared.gui_items.badge.GUIItem.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.badge.GUIItem"
}

### gui.shared.gui_items.badge.GUIItem.nationName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.badge.GUIItem"
}

### gui.shared.gui_items.badge.GUIItem.nationUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.badge.GUIItem"
}

### gui.shared.gui_items.badge.GUIItem.strCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.badge.GUIItem"
}

### gui.shared.gui_items.badge.IRTSBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isVisible"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.gui_items.badge.IRTSBattlesController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.IRTSBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.LAST_BADGES_VISIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.badge.RTSBadge

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_rtsController", 
    "isVisibleAsAchievable"
  ], 
  "bases": [
    "gui.shared.gui_items.badge.Badge"
  ]
}

### gui.shared.gui_items.badge.RTSBadge.isVisibleAsAchievable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.badge.RTSBadge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "cmp(x, y) -> integer\n\nReturn negative if x<y, zero if x==y, positive if x>y.", 
    "kind": "native_callable"
  }
}

### gui.shared.gui_items.badge.getAwardBadgeIconPath

- Kind: function
- Signature: (size, badgeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "size", 
      "badgeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/settings.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.getBadgeHighlightIconPath

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/settings.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.badge.getBadgeIconPath

- Kind: function
- Signature: (size, badgeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "size", 
      "badgeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/settings.py", 
    "first_line": 49, 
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

- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings._getValue (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings._readSection (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings._readUserSection (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings._setValue (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.clearCache (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.convert (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.getCounters (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.getFavorites (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.getFilter (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.getManualData (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.getNotifications (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.getSettings (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.rebindKey (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.setCounters (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.setFavorites (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.setFilter (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.setManualData (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.setNotifications (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.setSettings (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.badge.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.badge.BADGES_ICONS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.badge.BADGE — DECLARES_METHOD → gui.shared.gui_items.badge.BADGE.badgeDescriptor (Runtime class dictionary)
- gui.shared.gui_items.badge.BADGE — DECLARES_METHOD → gui.shared.gui_items.badge.BADGE.badgeName (Runtime class dictionary)
- gui.shared.gui_items.badge.BADGE — DECLARES_METHOD → gui.shared.gui_items.badge.BADGE.getShortName (Runtime class dictionary)
- gui.shared.gui_items.badge.BADGE — DECLARES_METHOD → gui.shared.gui_items.badge.BADGE.longBadgeDescriptor (Runtime class dictionary)
- gui.shared.gui_items.badge.BADGE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.badge.BadgeLayouts — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.badge.BadgeTypes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge._Badge__checkLayout (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge._Badge__checkType (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge._Badge__getIconPath (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge._compare (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getAwardBadgeIcon (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getBadgeClass (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getBadgeIDFromIconPath (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getBadgeVO (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getBigIcon (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getBigIconById (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getDynamicContent (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getHighlightIcon (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getHugeIcon (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getIconPostfix (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getIconX110 (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getIconX320 (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getLongUserDescription (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getName (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getShortUserName (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getSmallIconById (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getSuffixSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getSuffixSmallIconByID (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getThumbnailIcon (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getUserDescription (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getUserName (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.getWeight (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.hasDynamicContent (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.isCollapsible (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.isNew (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.isObsolete (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.isPrefixLayout (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.isSuffixLayout (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — DECLARES_METHOD → gui.shared.gui_items.badge.Badge.isVisibleAsAchievable (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.badge.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.badge.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.gui_items.badge.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.badge.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.gui_items.badge.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.badge.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.gui_items.badge.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.badge.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.gui_items.badge.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.badge.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.gui_items.badge.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.badge.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.gui_items.badge.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.badge.GUIItem — DECLARES_METHOD → gui.shared.gui_items.badge.GUIItem._compare (Runtime class dictionary)
- gui.shared.gui_items.badge.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.badge.GUIItem.innationID (Runtime property descriptor)
- gui.shared.gui_items.badge.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.badge.GUIItem.intCD (Runtime property descriptor)
- gui.shared.gui_items.badge.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.badge.GUIItem.intCDO (Runtime property descriptor)
- gui.shared.gui_items.badge.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.badge.GUIItem.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.badge.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.badge.GUIItem.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.badge.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.badge.GUIItem.nationID (Runtime property descriptor)
- gui.shared.gui_items.badge.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.badge.GUIItem.nationName (Runtime property descriptor)
- gui.shared.gui_items.badge.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.badge.GUIItem.nationUserName (Runtime property descriptor)
- gui.shared.gui_items.badge.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.badge.GUIItem.strCD (Runtime property descriptor)
- gui.shared.gui_items.badge.GUIItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.badge.IRTSBattlesController — DECLARES_METHOD → gui.shared.gui_items.badge.IRTSBattlesController.isVisible (Runtime class dictionary)
- gui.shared.gui_items.badge.IRTSBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.badge.RTSBadge — DECLARES_METHOD → gui.shared.gui_items.badge.RTSBadge.isVisibleAsAchievable (Runtime class dictionary)
- gui.shared.gui_items.badge.RTSBadge — INHERITS → gui.shared.gui_items.badge.Badge (Runtime class __bases__)
- gui.shared.gui_items.badge — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.badge — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.badge — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.shared.gui_items.badge — IMPORTS → re (Runtime module namespace reference)
- gui.shared.gui_items.badge — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:56Z | runtime_introspection | Read-only REPL inventory: 129 symbols and 126 relationships.
