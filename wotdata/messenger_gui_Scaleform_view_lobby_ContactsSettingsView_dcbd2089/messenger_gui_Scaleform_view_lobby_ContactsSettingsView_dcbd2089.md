# messenger.gui.Scaleform.view.lobby.ContactsSettingsView runtime API

- Module: messenger.gui.Scaleform.view.lobby.ContactsSettingsView
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:04Z
- Symbols: 105
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AccountSettings", 
    "CONTACTS", 
    "ContactsSettingsView", 
    "ContactsSettingsViewMeta", 
    "ISettingsCore", 
    "MESSENGER", 
    "absolute_import", 
    "dependency"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings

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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.CONTACTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ContactsSettingsView__checkIsDataChanged", 
    "_getInitDataObject", 
    "_populate", 
    "messagesNotFromContacts", 
    "onOk", 
    "settingsCore", 
    "showOfflineUsers", 
    "showOthers"
  ], 
  "bases": [
    "messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView._ContactsSettingsView__checkIsDataChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/ContactsSettingsView.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView._getInitDataObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/ContactsSettingsView.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/ContactsSettingsView.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView.messagesNotFromContacts

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/ContactsSettingsView.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView.onOk

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/ContactsSettingsView.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView.showOfflineUsers

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/ContactsSettingsView.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView.showOthers

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/ContactsSettingsView.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "messagesNotFromContacts", 
    "showOfflineUsers", 
    "showOthers"
  ], 
  "bases": [
    "messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsViewMeta.messagesNotFromContacts

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/meta/ContactsSettingsViewMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsViewMeta.showOfflineUsers

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/meta/ContactsSettingsViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsViewMeta.showOthers

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/meta/ContactsSettingsViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore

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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore", 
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

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1324, 
  "attribute_names": [
    "BATTLE_HISTORY_DOWNMESSAGE", 
    "BATTLE_HISTORY_HEADER", 
    "BATTLE_HISTORY_LATESTMESSAGE", 
    "BATTLE_HISTORY_TITLE", 
    "BATTLE_HISTORY_UPMESSAGE", 
    "BATTLE_RECEIVERS_CHATISLOCKED", 
    "BATTLE_RECEIVERS_CHATISLOCKEDCOUNTRYCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDOTHERCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDPARENTALCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDTOOLTIP", 
    "BATTLE_RECEIVERS_COMMON", 
    "BATTLE_RECEIVERS_SQUAD", 
    "BATTLE_RECEIVERS_TEAM", 
    "BATTLE_TOOLTIPS_CANCEL", 
    "BATTLE_TOOLTIPS_CHANGERECEIVER", 
    "BATTLE_TOOLTIPS_DEFAULT", 
    "BATTLE_TOOLTIPS_DURINGCHAT", 
    "BATTLE_TOOLTIPS_MUTEPLAYER", 
    "BATTLE_TOOLTIPS_SEND", 
    "BATTLE_TOOLTIPS_STARTCHAT", 
    "BATTLE_TOOLTIPS_TOXICMESSAGE", 
    "BATTLE_TOOLTIPS_USINGCHAT", 
    "BATTLE_TOOLTIPS_WITHSQUAD", 
    "BATTLE_UNKNOWN_ALLY", 
    "BATTLE_UNKNOWN_ENEMY", 
    "CHAT_ACTION_BROADCAST_BATTLE_MESSAGE", 
    "CHAT_ACTION_BROADCAST_UNIT_MESSAGE", 
    "CHAT_ACTION_ENUM", 
    "CHAT_ACTION_FIND_USERS_BY_NAME", 
    "CHAT_ACTION_GET_VOIP_CREDENTIALS", 
    "CHAT_ERROR_CANNOT_BAN_ONESELF", 
    "CHAT_ERROR_ENUM", 
    "CHAT_ERROR_GENERIC_ERROR", 
    "CHAT_ERROR_IS_BUSY", 
    "CHAT_ERROR_NOT_ALLOWED", 
    "CHAT_ERROR_NOT_READY", 
    "CHAT_ERROR_USER_NOT_FOUND", 
    "CHAT_ERROR_WRONG_ARGS", 
    "CHAT_KOREAMESSAGE_CURFEW", 
    "CHAT_KOREAMESSAGE_DAILYLIMIT", 
    "CHAT_KOREAMESSAGE_WEEKLYLIMIT", 
    "CHAT_PARENTCONTROLMESSAGE_TIMELIMIT", 
    "CHAT_PERSONALMESSAGE_WARNINGBODY", 
    "CHAT_PERSONALMESSAGE_WARNINGHEAD", 
    "CHAT_POSTBATTLESHARING_LABEL", 
    "CHAT_TOXICMESSAGES_BLOCKEDMESSAGE", 
    "CLIENT_ACTION_ADD_FRIEND", 
    "CLIENT_ACTION_ADD_GROUP", 
    "CLIENT_ACTION_ADD_IGNORED", 
    "CLIENT_ACTION_APPROVE_FRIENDSHIP", 
    "CLIENT_ACTION_CANCEL_FRIENDSHIP", 
    "CLIENT_ACTION_CHANGE_GROUP", 
    "CLIENT_ACTION_CREATE_USER_ROOM", 
    "CLIENT_ACTION_ENUM", 
    "CLIENT_ACTION_FIND_USERS_BY_PREFIX", 
    "CLIENT_ACTION_JOIN_USER_ROOM", 
    "CLIENT_ACTION_LEAVE_USER_ROOM", 
    "CLIENT_ACTION_REMOVE_FRIEND", 
    "CLIENT_ACTION_REMOVE_IGNORED", 
    "CLIENT_ACTION_REMOVE_NOTE", 
    "CLIENT_ACTION_RQ_FRIENDSHIP", 
    "CLIENT_ACTION_RQ_HISTORY", 
    "CLIENT_ACTION_SEARCH_USER_ROOM", 
    "CLIENT_ACTION_SEND_MESSAGE", 
    "CLIENT_ACTION_SET_MUTE", 
    "CLIENT_ACTION_SET_NOTE", 
    "CLIENT_ACTION_UNSET_MUTE", 
    "CLIENT_BATTLE_ROYALE_SQUAD_DISABLEVOIP", 
    "CLIENT_COMMENDATIONS_COMMS_MUTUAL", 
    "CLIENT_COMMENDATIONS_COMMS_RECEIVED", 
    "CLIENT_COMMENDATIONS_COMMS_SENT", 
    "CLIENT_COMP7_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_ALLIES", 
    "CLIENT_DYNSQUAD_CREATED_ENEMIES", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_USER", 
    "CLIENT_DYNSQUAD_INVITERECEIVED", 
    "CLIENT_DYNSQUAD_INVITERECEIVED_ANONYMIZED", 
    "CLIENT_DYNSQUAD_INVITESENT", 
    "CLIENT_ERRORS_COMMANDINCOOLDOWN_SUSPENDEDTEXT", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN_WO_PERIOD", 
    "CLIENT_ERROR_BROADCASTINCOOLDOWN", 
    "CLIENT_ERROR_CHANNEL_ENUM", 
    "CLIENT_ERROR_CHANNEL_LIMIT_REACHED", 
    "CLIENT_ERROR_CHANNEL_NAME_ALREADY_EXISTS", 
    "CLIENT_ERROR_CHANNEL_NAME_EMPTY", 
    "CLIENT_ERROR_CHANNEL_NAME_INVALID", 
    "CLIENT_ERROR_CHANNEL_PASSWORDS_NOT_EQUALS", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_EMPTY", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_INVALID", 
    "CLIENT_ERROR_CHANNEL_RETYPE_EMPTY", 
    "CLIENT_ERROR_CHANNEL_RETYPE_INVALID", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_LIMITED", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_UNLIMITED", 
    "CLIENT_ERROR_COMMAND_GENERIC_ERROR", 
    "CLIENT_ERROR_COMMAND_IN_COOLDOWN_WO_NAME", 
    "CLIENT_ERROR_COMMAND_NOT_SUPPORTED", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_PERIOD", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_TYPE", 
    "CLIENT_ERROR_COMMAND_WRONG_PLAYER_NAME", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_CONTACT_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ENUM", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_APPROVED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_CANCELED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_RQ_PROCESS", 
    "CLIENT_ERROR_CONTACT_GROUP_EMPTY", 
    "CLIENT_ERROR_CONTACT_GROUP_EXISTS", 
    "CLIENT_ERROR_CONTACT_GROUP_INVALID_NAME", 
    "CLIENT_ERROR_CONTACT_GROUP_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_MUTED_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_NOTE_EMPTY", 
    "CLIENT_ERROR_CONTACT_NOTE_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_LIMIT_CHANNEL_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_ENUM", 
    "CLIENT_ERROR_LIMIT_GROUP_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_MAX_BLOCK_ITEMS", 
    "CLIENT_ERROR_LIMIT_MAX_GROUP", 
    "CLIENT_ERROR_LIMIT_MAX_ROSTER_ITEMS", 
    "CLIENT_ERROR_LIMIT_NOTE_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_PWD_INVALID_LENGTH", 
    "CLIENT_ERROR_SHARED_DBID_INVALID", 
    "CLIENT_ERROR_SHARED_ENUM", 
    "CLIENT_ERROR_SHARED_GENERIC", 
    "CLIENT_ERROR_SHARED_LOCKED", 
    "CLIENT_ERROR_SHARED_NAME_EMPTY", 
    "CLIENT_ERROR_SHARED_NAME_INVALID", 
    "CLIENT_ERROR_SHARED_NOT_CONNECTED", 
    "CLIENT_ERROR_SHARED_NOT_SUPPORTED", 
    "CLIENT_ERROR_SHARED_TRY_LATER", 
    "CLIENT_ERROR_SHARED_WAITING_BEFORE_START", 
    "CLIENT_ERROR_SHARED_WRONG_ARGS", 
    "CLIENT_INFORMATION_ADDTOFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_EMPTYSEARCHRESULT_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_SETMUTED_MESSAGE", 
    "CLIENT_INFORMATION_UNSETMUTED_MESSAGE", 
    "CLIENT_WARNING_AFKWARNING_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_TITLE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_TITLE", 
    "COMMAND_ACCEPTINVITE", 
    "COMMAND_ADDFRIEND", 
    "COMMAND_ADDIGNORED", 
    "COMMAND_BROADCAST", 
    "COMMAND_CREATECHATCHANNEL", 
    "COMMAND_CREATEINVITE", 
    "COMMAND_CREATEPRIVATE", 
    "COMMAND_FINDCHATCHANNELS", 
    "COMMAND_FINDUSER", 
    "COMMAND_GETACTIVEINVITES", 
    "COMMAND_GETARCHIVEINVITES", 
    "COMMAND_GETMEMBERSCOUNT", 
    "COMMAND_LEAVECHATCHANNEL", 
    "COMMAND_REJECTINVITE", 
    "COMMAND_REMOVEFRIEND", 
    "COMMAND_REMOVEIGNORED", 
    "COMMAND_REQUESTCHATCHANNELMEMBERS", 
    "COMMAND_REQUESTSYSTEMCHATCHANNELS", 
    "COMMAND_SETMUTED", 
    "COMMAND_SUCCESS_ENUM", 
    "COMMAND_SUCCESS_USERBAN", 
    "COMMAND_SUCCESS_USERUNBAN", 
    "COMMAND_UNSETMUTED", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
  

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.chat_action

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.chat_error

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.client_action

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.client_error_channel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.client_error_contact

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.client_error_limit

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.client_error_shared

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.command_success

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.currencyUpdateSelect

- Kind: method
- Signature: (cls, operationName, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "operationName", 
      "currencyName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.listview_emptylist

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.personalMissionText

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.server_error_user_room_creation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1489, 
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

- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings._getValue (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings._readSection (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings._readUserSection (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings._setValue (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.clearCache (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.clearVersionedRules (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.completeVersionedRules (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.convert (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getBattleHints (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getCounters (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getFavorites (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getFilter (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getFilterDefault (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getFilterDefaults (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getManualData (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getNewbieHints (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getNotificationDefault (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getNotifications (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getSessionSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getSettingsDefault (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getUIFlag (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.isCleanPC (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.rebindKey (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setBattleHints (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setCounters (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setFavorites (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setFilter (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setManualData (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setNewbieHints (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setNotifications (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setSessionSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setUIFlag (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsViewMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsViewMeta.messagesNotFromContacts (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsViewMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsViewMeta.showOfflineUsers (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsViewMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsViewMeta.showOthers (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsViewMeta — INHERITS → messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView._ContactsSettingsView__checkIsDataChanged (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView._getInitDataObject (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView._populate (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView.messagesNotFromContacts (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView.onOk (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView.showOfflineUsers (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView.showOthers (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ContactsSettingsView — INHERITS → messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.applySetting (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.applySettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.applyStorages (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.clear (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.clearStorages (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.confirmChanges (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.fini (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.getApplyMethod (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.getSetting (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.init (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.isSettingChanged (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.packSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.previewSetting (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.revertSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.interfaceScale (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.isReady (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.options (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.serverSettings (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore.storages (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.chat_action (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.chat_error (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.client_action (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.client_error_channel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.client_error_contact (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.client_error_limit (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.client_error_shared (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.command_success (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.currencyUpdateSelect (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.listview_emptylist (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.personalMissionText (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER.server_error_user_room_creation (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView.MESSENGER — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsSettingsView — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:04Z | runtime_introspection | Read-only REPL inventory: 105 symbols and 104 relationships.
