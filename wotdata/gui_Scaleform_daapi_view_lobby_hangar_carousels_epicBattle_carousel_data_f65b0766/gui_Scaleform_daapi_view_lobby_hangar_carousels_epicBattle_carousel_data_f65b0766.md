# gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider runtime API

- Module: gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:37Z
- Symbols: 464
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AccountSettings", 
    "EpicBattleCarouselDataProvider", 
    "GUI_NATIONS_ORDER_INDEX", 
    "HangarCarouselDataProvider", 
    "IEpicBattleMetaGameController", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "R", 
    "UNLOCK_VEHICLES_IN_BATTLE_HINTS", 
    "VEHICLE_TYPES_ORDER_INDICES", 
    "Vehicle", 
    "_FRONT_SUPPLY_ITEMS", 
    "_SUPPLY_ITEMS", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "int2roman", 
    "isVehLevelUnlockableInBattle", 
    "makeTooltip", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_EpicBattleCarouselDataProvider__buildSeparatorItems", 
    "_EpicBattleCarouselDataProvider__epicController", 
    "_EpicBattleCarouselDataProvider__getLevelInfo", 
    "_EpicBattleCarouselDataProvider__isHintsShown", 
    "_buildVehicle", 
    "_buildVehicleItems", 
    "_getFrontIndices", 
    "_getSupplyIndices", 
    "_isSuitableForQueue", 
    "_vehicleComparisonKey", 
    "applyFilter", 
    "clear", 
    "collection", 
    "getCurrentVehiclesCount", 
    "getIndexToScroll", 
    "updateVehicles"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.carousel_data_provider.HangarCarouselDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider._EpicBattleCarouselDataProvider__buildSeparatorItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider._EpicBattleCarouselDataProvider__getLevelInfo

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider._EpicBattleCarouselDataProvider__isHintsShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider._buildVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider._buildVehicleItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider._getFrontIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider._getSupplyIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider._isSuitableForQueue

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider._vehicleComparisonKey

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider.applyFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceApply"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider.getCurrentVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider.getIndexToScroll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider.updateVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehiclesCDs", 
      "filterCriteria", 
      "forceUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_HangarCarouselDataProvider__hangarGuiCtrl", 
    "_buildFrontSupplyItems", 
    "_buildRentPromitionVehicleItems", 
    "_buildSupplyItems", 
    "_buildTelecomRentalVehicleItems", 
    "_buildVehicle", 
    "_buildVehicleItems", 
    "_dispose", 
    "_getAdditionalItemsIndexes", 
    "_getFrontAdditionalItemsIndexes", 
    "_getFrontIndices", 
    "_getSupplyIndices", 
    "_isSuitableForQueue", 
    "_isTelecomRentalsEnabled", 
    "_lobbyContext", 
    "_onTelecomPendingRentChanged", 
    "_onTelecomRentalsChanged", 
    "_populate", 
    "_setBaseCriteria", 
    "_updateDynamicFilters", 
    "clear", 
    "collection", 
    "getCurrentVehiclesCount", 
    "getHiddenDynamicFilters", 
    "updateDynamicFilters", 
    "updateSupplies"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._buildFrontSupplyItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._buildRentPromitionVehicleItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._buildSupplyItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._buildTelecomRentalVehicleItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._buildVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._buildVehicleItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._getAdditionalItemsIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._getFrontAdditionalItemsIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._getFrontIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._getSupplyIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._isSuitableForQueue

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._isTelecomRentalsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._onTelecomPendingRentChanged

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._onTelecomRentalsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._setBaseCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._updateDynamicFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider.getCurrentVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider.getHiddenDynamicFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider.updateDynamicFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider.updateSupplies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/carousel_data_provider.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "skillIDArray", 
      "vehicleCD", 
      "callback", 
      "classVehs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skillID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showDefaultTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.UNLOCK_VEHICLES_IN_BATTLE_HINTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle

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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider._FRONT_SUPPLY_ITEMS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ALL", 
    "RENT_TANK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider._SUPPLY_ITEMS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "BUY_SLOT", 
    "BUY_TANK", 
    "RESTORE_TANK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.isVehLevelUnlockableInBattle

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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "header", 
      "body", 
      "note", 
      "attention"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 135, 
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

- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider._EpicBattleCarouselDataProvider__buildSeparatorItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider._EpicBattleCarouselDataProvider__getLevelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider._EpicBattleCarouselDataProvider__isHintsShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider._buildVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider._getFrontIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider._getSupplyIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider._isSuitableForQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider.getCurrentVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider.getIndexToScroll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider.updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.EpicBattleCarouselDataProvider — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.carousel_data_provider.HangarCarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._buildFrontSupplyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._buildRentPromitionVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._buildSupplyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._buildTelecomRentalVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._buildVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._getAdditionalItemsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._getFrontAdditionalItemsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._getFrontIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._getSupplyIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._isSuitableForQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._isTelecomRentalsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._onTelecomPendingRentChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._onTelecomRentalsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._setBaseCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider._updateDynamicFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider.getCurrentVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider.getHiddenDynamicFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider.updateDynamicFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider.updateSupplies (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.HangarCarouselDataProvider — INHERITS → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._buildCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._sortByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.clearCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.copyCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getRentPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getShopIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasLockMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.initCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isGroupReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.mayRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.mayRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.setCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.setOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.battleAbilities (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.battleBoosters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.bonuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.buyPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.canSell (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.canTradeIn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.canTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.clanLock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.compactDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.consumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.crew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.crewIndices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.discountPercentage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.engine (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.fuelTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.fullDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.groupIDs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasConsumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasShells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.hasTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.health (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.iconContour (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.iconSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.iconUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.invID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAlive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isBroken (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isCollectible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isCrewFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isDisabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isExternalRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isFavorite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isFullyElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isInBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isInUnit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isModeHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isObserver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isPurchased (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRentable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRented (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isScout (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isSecret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isSelected (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isTelecom (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isWotPlus (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.isXPToTman (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.lastCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.lock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.longUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.minRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.minRentPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.miscAttrs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.modelState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.modules (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.optDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.postProgression (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.radio (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rentCompensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.repairCost (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.restorePrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.roleActions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.roleLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.searchableUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.setupLayouts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.shells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.shortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.tags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.typeDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.typeUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.unlockedBy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle.xp (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider._FRONT_SUPPLY_ITEMS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider._SUPPLY_ITEMS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.carousel_data_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:37Z | runtime_introspection | Read-only REPL inventory: 464 symbols and 461 relationships.
