# gui.impl.lobby.tank_setup.optional_devices_assistant.hangar runtime API

- Module: gui.impl.lobby.tank_setup.optional_devices_assistant.hangar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:46Z
- Symbols: 519
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "AccountSettings", 
    "BaseSubModelView", 
    "EVENT_BUS_SCOPE", 
    "GenericOptionalDevice", 
    "IComp7Controller", 
    "IItemsCache", 
    "IWotPlusController", 
    "ODAItem", 
    "OdaUItype", 
    "OptDeviceAssistPresetUI", 
    "OptDeviceAssistType", 
    "OptionalDevicesAssistant", 
    "OptionalDevicesAssistantCtrl", 
    "OptionalDevicesAssistantItemType", 
    "OptionalDevicesAssistantModeTypeEnum", 
    "OptionalDevicesAssistantStateEnum", 
    "OptionalDevicesAssistantView", 
    "PresetType", 
    "QUEUE_TYPE", 
    "Vehicle", 
    "_GENERIC_INT_TYPE_TO_UI_ENUM", 
    "args2params", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventBus", 
    "typing"
  ]
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings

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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_isLoaded", 
    "_removeListeners", 
    "_viewModel", 
    "finalize", 
    "initialize", 
    "isLoaded", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic", 
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView.isLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.EVENT_BUS_SCOPE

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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.GenericOptionalDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ADDIT_INVISIBILITY_DEVICE", 
    "AIMING_STABILIZER", 
    "ANTIFRAGMENTATION_LINING", 
    "CAMOUFLAGE_NET", 
    "COATED_OPTICS", 
    "COMMANDERS_VIEW", 
    "ENHANCED_AIM_DRIVES", 
    "GROUSERS", 
    "HEALTH_RESERVE", 
    "IMPROVED_CONFIGURATION", 
    "IMPROVED_SIGHTS", 
    "MODERNIZED_AIM_DRIVES_AIMING_STABILIZER", 
    "MODERNIZED_EXTRA_HEALTH_RESERVE_ANTIFRAGMENTATION_LINING", 
    "MODERNIZED_IMPROVED_SIGHTS_ENHANCED_AIM_DRIVES", 
    "MODERNIZED_TURBOCHARGER_ROTATION_MECHANISM", 
    "RADIO_COMMUNICATION", 
    "RAMMER", 
    "ROTATION_MECHANISM", 
    "STEREOSCOPE", 
    "TURBOCHARGER", 
    "VENTILATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "retryTimes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache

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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "expirySecondsInFuture"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "orderSets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "getItemsType", 
    "getPopularity", 
    "setItems", 
    "setPopularity"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_item.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_item.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem.getItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_item.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem.getPopularity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_item.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_item.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem.setPopularity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_item.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OdaUItype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COMBINED", 
    "LINKED", 
    "NODATA", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getIsDataOutdated", 
    "getModeType", 
    "getOptionalDevicesAssistantItems", 
    "getOptionalDevicesAssistantItemsType", 
    "getOptionalDevicesResultType", 
    "getPresetTypeType", 
    "getSourceVehicleCompDescr", 
    "presetType", 
    "setIsDataOutdated", 
    "setModeType", 
    "setOptionalDevicesAssistantItems", 
    "setOptionalDevicesResultType", 
    "setSourceVehicleCompDescr"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_preset.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getIsDataOutdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_preset.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getModeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_preset.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getOptionalDevicesAssistantItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_preset.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getOptionalDevicesAssistantItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_preset.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getOptionalDevicesResultType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_preset.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getPresetTypeType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_preset.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getSourceVehicleCompDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_preset.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.presetType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.setIsDataOutdated

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_preset.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.setModeType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_preset.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.setOptionalDevicesAssistantItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_preset.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.setOptionalDevicesResultType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_preset.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.setSourceVehicleCompDescr

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_preset.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COMBINED", 
    "LINKED", 
    "NODATA", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistant

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "SELECTED_PRESET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "OPT_DEVICE_ASSIST_DATA_CHANGED", 
    "_OptionalDevicesAssistantCtrl__isDataRetrievingAllowed", 
    "_OptionalDevicesAssistantCtrl__onOptDevAssistLocalDataChanged", 
    "_PREBATTLE_TYPES_TO_LOADOUT_TYPE", 
    "_SUPPORTED_PREBATTLE_TYPES", 
    "_platoonCtrl", 
    "_sortOptDevicesPresets", 
    "_wotPlusCtrl", 
    "addSupportedBattleType", 
    "deleteClientCacheFile", 
    "destroy", 
    "fillRemotePresets", 
    "getMostPopularLoadout", 
    "getPopularOptDevicesPresets", 
    "heatCache", 
    "prbEntity", 
    "remoteClientCacheUpdatedAt", 
    "start", 
    "stop", 
    "vehicleHasLoadout"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__isDataRetrievingAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__onOptDevAssistLocalDataChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl._sortOptDevicesPresets

- Kind: method
- Signature: (self, vehicle, common, legendary)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "common", 
      "legendary"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.addSupportedBattleType

- Kind: method
- Signature: (cls, battleType, loadoutType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "battleType", 
      "loadoutType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.deleteClientCacheFile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.fillRemotePresets

- Kind: method
- Signature: (self, presets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.getMostPopularLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.getPopularOptDevicesPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.heatCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.remoteClientCacheUpdatedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.vehicleHasLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantItemType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ADDITINVISIBILITYDEVICE", 
    "AIMINGSTABILIZER", 
    "ANTIFRAGMENTATIONLINING", 
    "CAMOUFLAGENET", 
    "COATEDOPTICS", 
    "COMMANDERSVIEW", 
    "EMPTY", 
    "ENHANCEDAIMDRIVES", 
    "GROUSERS", 
    "HEALTHRESERVE", 
    "IMPROVEDCONFIGURATION", 
    "IMPROVEDSIGHTS", 
    "MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "RADIOCOMMUNICATION", 
    "RAMMER", 
    "ROTATIONMECHANISM", 
    "STEREOSCOPE", 
    "TURBOCHARGER", 
    "VENTILATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantModeTypeEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMP7", 
    "RANDOM", 
    "UNKNOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantStateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "HIDDEN", 
    "NODATAATALL", 
    "NOTSUITABLEVEHICLE", 
    "VISIBLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_OptionalDevicesAssistantView__createPreset", 
    "_OptionalDevicesAssistantView__isSuitableVehicle", 
    "_OptionalDevicesAssistantView__isVehicleDataAvailable", 
    "_OptionalDevicesAssistantView__onDataChanged", 
    "_OptionalDevicesAssistantView__onPresetSelected", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_comp7onslaughtCtrl", 
    "_fillVehicleLoadoutsData", 
    "_itemsCache", 
    "_queueType", 
    "_removeListeners", 
    "_wotPlusCtrl", 
    "fillModel", 
    "onLoading", 
    "showHiddenState", 
    "showNoDataState", 
    "updateVehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__createPreset

- Kind: method
- Signature: (self, presetType, resultType, resultVehicle, loadouts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "presetType", 
      "resultType", 
      "resultVehicle", 
      "loadouts"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isVehicleDataAvailable

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onDataChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onPresetSelected

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView", 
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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._fillVehicleLoadoutsData

- Kind: method
- Signature: (self, loadouts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadouts"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView.fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView.showHiddenState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView.showNoDataState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView.updateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.PresetType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMMON", 
    "LEGENDARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.QUEUE_TYPE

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

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle"
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.g_currentVehicle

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView.finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView.initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView.isLoaded (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.BaseSubModelView — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.GenericOptionalDevice — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getRanksConfig (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getViewData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isAvailable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isFrozen (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isModePrbActive (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isQualificationActive (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.activityPoints (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.banDuration (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.bans (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.battleModifiers (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isBanned (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isElite (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.isOffline (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.leaderboard (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.progression (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.qualificationState (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.rating (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.subModes (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem.getItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem.getItemsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem.getPopularity (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem.setItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem.setPopularity (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.ODAItem — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OdaUItype — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getIsDataOutdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getModeType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getOptionalDevicesAssistantItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getOptionalDevicesAssistantItemsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getOptionalDevicesResultType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getPresetTypeType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.getSourceVehicleCompDescr (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.setIsDataOutdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.setModeType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.setOptionalDevicesAssistantItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.setOptionalDevicesResultType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.setSourceVehicleCompDescr (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI.presetType (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistPresetUI — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptDeviceAssistType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__isDataRetrievingAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__onOptDevAssistLocalDataChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl._sortOptDevicesPresets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.addSupportedBattleType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.deleteClientCacheFile (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.destroy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.fillRemotePresets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.getMostPopularLoadout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.getPopularOptDevicesPresets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.heatCache (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.start (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.stop (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.vehicleHasLoadout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.prbEntity (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl.remoteClientCacheUpdatedAt (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantCtrl — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantItemType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantModeTypeEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantStateEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__createPreset (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isSuitableVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isVehicleDataAvailable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onDataChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onPresetSelected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._fillVehicleLoadoutsData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView.fillModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView.showHiddenState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView.showNoDataState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistantView — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.OptionalDevicesAssistant — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.PresetType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._buildCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._compare (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._getDescriptor (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._getShortInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._mayPurchase (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._sortByType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.clearCustomState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.copyCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAnchors (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getCustomState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getMechanics (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getRentPackage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasLockMode (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasStyle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.initCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.installPostProgression (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isGroupReady (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.mayRent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.mayRestore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.setCustomState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.setOutfits (Runtime class dictionary)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.battleAbilities (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.battleBoosters (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.bonuses (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.buyPrices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.canSell (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.canTradeIn (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.canTradeOff (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.chassis (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.clanLock (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.compactDescr (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.consumables (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.crew (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.crewIndices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.discountPercentage (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.engine (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.fuelTank (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.fullDescription (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.groupIDs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.gun (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasConsumables (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasCrew (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasShells (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.hasTurrets (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.health (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.icon (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.iconContour (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.iconSmall (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.iconUnique (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.invID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAlive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isBroken (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCollectible (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCrewFull (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isDisabled (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isElite (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isEvent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isExternalRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isFavorite (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isFullyElite (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isInBattle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isInUnit (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isModeHidden (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isObserver (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPremium (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isPurchased (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRentable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRented (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isScout (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isSecret (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isSelected (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isSpecial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTelecom (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isUnique (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isWotPlus (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.isXPToTman (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.lastCrew (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.level (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.lock (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.longUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.minRentDuration (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.minRentPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.miscAttrs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.modelState (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.modules (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.name (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.optDevices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.outfits (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.postProgression (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.radio (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentCompensation (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentPackages (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.repairCost (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.restorePrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.role (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.roleActions (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.roleLabel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.searchableUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.settings (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.setupLayouts (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.shells (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.shortUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.tags (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.turret (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.type (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.typeDescr (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.typeUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.unlockedBy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.userName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle.xp (Runtime property descriptor)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.optional_devices_assistant.hangar — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:46Z | runtime_introspection | Read-only REPL inventory: 519 symbols and 520 relationships.
