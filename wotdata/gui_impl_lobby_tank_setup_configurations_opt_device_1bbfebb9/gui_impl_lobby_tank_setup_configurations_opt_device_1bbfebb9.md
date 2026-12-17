# gui.impl.lobby.tank_setup.configurations.opt_device runtime API

- Module: gui.impl.lobby.tank_setup.configurations.opt_device
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:33Z
- Symbols: 132
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.configurations.opt_device

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "AccountSettings", 
    "BaseSelectedFilters", 
    "BaseTankSetupTabsController", 
    "Currency", 
    "DeluxeOptDeviceProvider", 
    "IItemsCache", 
    "ModernisedOptDeviceProvider", 
    "OptDeviceIntroductionController", 
    "OptDeviceSelectedFilters", 
    "OptDeviceTabs", 
    "OptDeviceTabsController", 
    "SHOW_OPT_DEVICE_HINT", 
    "SHOW_OPT_DEVICE_HINT_TROPHY", 
    "SHOW_OPT_MODERNIZED_DEVICE_HINT", 
    "SimpleOptDeviceProvider", 
    "SlotCategories", 
    "TrophyOptDeviceProvider", 
    "dependency", 
    "getOptDeviceTabByItem", 
    "operator", 
    "tabUpdateFunc"
  ]
}

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings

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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_BaseSelectedFilters__filters", 
    "_addFilter", 
    "_clearFilters", 
    "_createSubFilterModel", 
    "_delFilter", 
    "_getFilteredItems", 
    "_selectedFilters", 
    "changeFilter", 
    "checkItem", 
    "clear", 
    "getItems", 
    "initFilters", 
    "resetFilters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters._addFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterName", 
      "filterMethod", 
      "op"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters._clearFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters._createSubFilterModel

- Kind: method
- Signature: (filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "filterName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters._delFilter

- Kind: method
- Signature: (self, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters._getFilteredItems

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "items"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.changeFilter

- Kind: method
- Signature: (self, filterName, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterName", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.checkItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.getItems

- Kind: method
- Signature: (self, items, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "items", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.initFilters

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.resetFilters

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/selected_filters.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createViewModel", 
    "_getAllProviders", 
    "_providers", 
    "getProvider"
  ], 
  "bases": [
    "gui.impl.common.tabs_controller.TabsController"
  ]
}

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController._createViewModel

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController._getAllProviders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController.getProvider

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.tank_setup.configurations.opt_device.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_fillHighlight", 
    "_getItemCriteria", 
    "_getItemSortKey", 
    "_lobbyCtx", 
    "createSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
  ]
}

### gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider._fillHighlight

- Kind: method
- Signature: (model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider._getItemSortKey

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache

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

### gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache"
}

### gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache"
}

### gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache", 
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

### gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache"
}

### gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_fillHighlight", 
    "_getItemCriteria", 
    "_getItemSortKey", 
    "_sortItems", 
    "createSlot", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider"
  ]
}

### gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider._fillHighlight

- Kind: method
- Signature: (model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider._getItemSortKey

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider._sortItems

- Kind: method
- Signature: (self, items, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "items", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceIntroductionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DELUXE_INTRO", 
    "INTRO_BY_TAB", 
    "MODERNIZED_INTRO", 
    "SETTINGS", 
    "TROPHY_INTRO", 
    "getIntroduction", 
    "itemsCache", 
    "setIntroductionValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceIntroductionController.getIntroduction

- Kind: method
- Signature: (cls, tabName, hasItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceIntroductionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tabName", 
      "hasItems"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceIntroductionController.setIntroductionValue

- Kind: method
- Signature: (cls, introName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceIntroductionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "introName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FIREPOWER", 
    "MOBILITY", 
    "STEALTH", 
    "SURVIVABILITY", 
    "_OptDeviceSelectedFilters__firepowerFilter", 
    "_OptDeviceSelectedFilters__mobilityFilter", 
    "_OptDeviceSelectedFilters__stealthFilter", 
    "_OptDeviceSelectedFilters__survivabilityFilter", 
    "changeFilter"
  ], 
  "bases": [
    "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
  ]
}

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters._OptDeviceSelectedFilters__firepowerFilter

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters._OptDeviceSelectedFilters__mobilityFilter

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters._OptDeviceSelectedFilters__stealthFilter

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters._OptDeviceSelectedFilters__survivabilityFilter

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters.changeFilter

- Kind: method
- Signature: (self, filterName, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterName", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "DELUXE", 
    "MODERNIZED", 
    "SIMPLE", 
    "TROPHY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_OptDeviceTabsController__updateSpecial", 
    "_getAllProviders", 
    "_updateDeluxe", 
    "_updateModernized", 
    "_updateSimple", 
    "_updateTrophy", 
    "getDefaultTab", 
    "getTabCurrency", 
    "tabOrderKey"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
  ]
}

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._OptDeviceTabsController__updateSpecial

- Kind: method
- Signature: (self, viewModel, tabName, isFirst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "viewModel", 
      "tabName", 
      "isFirst"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._getAllProviders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._updateDeluxe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._updateModernized

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._updateSimple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._updateTrophy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController.getDefaultTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController.getTabCurrency

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController.tabOrderKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.SHOW_OPT_DEVICE_HINT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.tank_setup.configurations.opt_device.SHOW_OPT_DEVICE_HINT_TROPHY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.tank_setup.configurations.opt_device.SHOW_OPT_MODERNIZED_DEVICE_HINT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.tank_setup.configurations.opt_device.SimpleOptDeviceProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getItemCriteria"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
  ]
}

### gui.impl.lobby.tank_setup.configurations.opt_device.SimpleOptDeviceProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.SimpleOptDeviceProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.SlotCategories

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_fillHighlight", 
    "_getItemCriteria", 
    "_getItemSortKey", 
    "_isInstallAllowed", 
    "_sortItems", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider"
  ]
}

### gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider._fillHighlight

- Kind: method
- Signature: (model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider._getItemSortKey

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider._isInstallAllowed

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider._sortItems

- Kind: method
- Signature: (self, items, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "items", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.getOptDeviceTabByItem

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.opt_device.tabUpdateFunc

- Kind: function
- Signature: (tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tabName"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 10, 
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

- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters._addFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters._clearFilters (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters._createSubFilterModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters._delFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters._getFilteredItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.changeFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.checkItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.getItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.initFilters (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.resetFilters (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController._createViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController.getProvider (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController — INHERITS → gui.impl.common.tabs_controller.TabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.Currency — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.Currency — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.Currency — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider._fillHighlight (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider._fillHighlight (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider._sortItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceIntroductionController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceIntroductionController.getIntroduction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceIntroductionController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceIntroductionController.setIntroductionValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceIntroductionController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters._OptDeviceSelectedFilters__firepowerFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters._OptDeviceSelectedFilters__mobilityFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters._OptDeviceSelectedFilters__stealthFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters._OptDeviceSelectedFilters__survivabilityFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters.changeFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters — INHERITS → gui.impl.auxiliary.selected_filters.BaseSelectedFilters (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._OptDeviceTabsController__updateSpecial (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._updateDeluxe (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._updateModernized (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._updateSimple (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._updateTrophy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController.getDefaultTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController.getTabCurrency (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController.tabOrderKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController — INHERITS → gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.SimpleOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.SimpleOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.SimpleOptDeviceProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.SlotCategories — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider._fillHighlight (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider._isInstallAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider._sortItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.configurations.opt_device — IMPORTS → operator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:33Z | runtime_introspection | Read-only REPL inventory: 132 symbols and 128 relationships.
