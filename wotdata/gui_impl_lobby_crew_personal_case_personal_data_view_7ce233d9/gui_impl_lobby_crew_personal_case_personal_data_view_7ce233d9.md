# gui.impl.lobby.crew.personal_case.personal_data_view runtime API

- Module: gui.impl.lobby.crew.personal_case.personal_data_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:00Z
- Symbols: 324
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.personal_case.personal_data_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "AccountSettings", 
    "CREW_SKINS_VIEWED", 
    "CREW_SKIN_PROPERTIES_MASKS", 
    "CompoundDataProvider", 
    "CrewSkin", 
    "CrewSkinUnequip", 
    "CrewSkinsDataProvider", 
    "DataCardState", 
    "DataCardType", 
    "DocumentsDataProvider", 
    "FilterPanelType", 
    "FilterPanelWidget", 
    "FilterState", 
    "GUI_ITEM_TYPE", 
    "GenderRestrictionsLocales", 
    "IItemsCache", 
    "ILobbyContext", 
    "IPersonalTab", 
    "IPlatoonController", 
    "PersonalDataCardModel", 
    "PersonalDataView", 
    "PersonalDataViewModel", 
    "R", 
    "TANKMAN_SEX", 
    "Tankman", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "args2params", 
    "backport", 
    "createBackportTooltipDecorator", 
    "createTooltipData", 
    "decorators", 
    "dependency", 
    "getPersonalDataCardTypeSettings", 
    "localizedFullName", 
    "showDocumentChangeDialog", 
    "showSkinApplyDialog", 
    "tankmen", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings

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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.CREW_SKINS_VIEWED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CREW_SKIN_PROPERTIES_MASKS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "EMPTY_MASK", 
    "NATION", 
    "SEX"
  ], 
  "bases": []
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_onProviderDataChanged", 
    "initialItemsCount", 
    "itemsCount", 
    "reinit", 
    "subscribe", 
    "unsubscribe", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider._onProviderDataChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.initialItemsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.itemsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.reinit

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_CrewSkin__freeCount", 
    "_CrewSkin__id", 
    "_CrewSkin__tankmenIDs", 
    "_crewSkinsConfig", 
    "_getDescriptor", 
    "_skinData", 
    "getDescription", 
    "getFirstName", 
    "getFreeCount", 
    "getHistorical", 
    "getID", 
    "getIconID", 
    "getIconName", 
    "getLastName", 
    "getLocalizedFullName", 
    "getNation", 
    "getNewCount", 
    "getRarity", 
    "getSex", 
    "getSoundSetID", 
    "getTankmenIDs", 
    "getTotalCount", 
    "inAccount", 
    "isNew"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin._crewSkinsConfig

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin._skinData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getFirstName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getFreeCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getHistorical

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getIconID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getLastName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getLocalizedFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getNewCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getRarity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getSex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getSoundSetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getTankmenIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getTotalCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.inAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.isNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinUnequip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinUnequip._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinUnequip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getConditionSortCriteria", 
    "_getFilterByPersonalDataTypeCriteria", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getSortKeyCriteria", 
    "_itemsGetter", 
    "_removeCurrentItemCriteria", 
    "reinit"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._getConditionSortCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._getFilterByPersonalDataTypeCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._getFiltersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._getInitialFilterCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 910, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._getSortKeyCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._itemsGetter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "initial"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 960, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._removeCurrentItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider.reinit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankman"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.DataCardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "DISABLED", 
    "SELECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.DataCardType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DOCUMENT", 
    "SKIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Document", 
    "_getConditionSortCriteria", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getSortKeyCriteria", 
    "_itemsGetter", 
    "_removeCurrentItemCriteria", 
    "reinit", 
    "tankman"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._getConditionSortCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._getFiltersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 995, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._getInitialFilterCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._getSortKeyCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._itemsGetter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "initial"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 1013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._removeCurrentItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider.reinit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankman"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 984, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BARRACKS", 
    "DEFAULT", 
    "MEMBERCHANGE", 
    "PERSONALDATA", 
    "TANKCHANGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_FilterPanelWidget__amountInfo", 
    "_FilterPanelWidget__fillModel", 
    "_FilterPanelWidget__hasDiscountAlert", 
    "_FilterPanelWidget__isSearchEnabled", 
    "_FilterPanelWidget__mainFilterSettings", 
    "_FilterPanelWidget__onPopoverStateUpdated", 
    "_FilterPanelWidget__onPopoverStatusChanged", 
    "_FilterPanelWidget__onResetFilter", 
    "_FilterPanelWidget__onSearch", 
    "_FilterPanelWidget__onUpdateFilter", 
    "_FilterPanelWidget__panelType", 
    "_FilterPanelWidget__popoverGroupSettings", 
    "_FilterPanelWidget__popoverTitle", 
    "_FilterPanelWidget__popoverTooltipBody", 
    "_FilterPanelWidget__popoverTooltipHeader", 
    "_FilterPanelWidget__popoverView", 
    "_FilterPanelWidget__searchPlaceholder", 
    "_FilterPanelWidget__searchString", 
    "_FilterPanelWidget__searchTooltipBody", 
    "_FilterPanelWidget__searchTooltipHeader", 
    "_FilterPanelWidget__showResetBtn", 
    "_FilterPanelWidget__state", 
    "_FilterPanelWidget__title", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "applyStateToModel", 
    "createPopOver", 
    "hasAppliedFilters", 
    "onPopoverTooltipCreated", 
    "refreshAmountInfo", 
    "resetState", 
    "updateAmountInfo", 
    "updateFilterToggleCounter", 
    "updateHasDiscountAlert", 
    "updatePopoverGroupSettings", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__fillModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initial"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__onPopoverStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__onPopoverStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__onResetFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__onSearch

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__onUpdateFilter

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.applyStateToModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.hasAppliedFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.refreshAmountInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.resetState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.updateAmountInfo

- Kind: method
- Signature: (self, filteredAmount, totalAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filteredAmount", 
      "totalAmount"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.updateFilterToggleCounter

- Kind: method
- Signature: (self, filterId, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterId", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.updateHasDiscountAlert

- Kind: method
- Signature: (self, hasDiscountAlert)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hasDiscountAlert"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.updatePopoverGroupSettings

- Kind: method
- Signature: (self, popoverGroupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "popoverGroupSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "GROUPS", 
    "_clear", 
    "_reinitState", 
    "clear", 
    "reinit", 
    "searchString", 
    "state", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterState._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterState._reinitState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initialState"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.reinit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.searchString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterState"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterState"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.update

- Kind: method
- Signature: (self, groupID, fieldID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.FilterState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupID", 
      "fieldID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.GUI_ITEM_TYPE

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

### gui.impl.lobby.crew.personal_case.personal_data_view.GenderRestrictionsLocales

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "KEYS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache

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

### gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext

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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPersonalTab

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onChangeTankman", 
    "onStopAnimations"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.IPersonalTab.onChangeTankman

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPersonalTab", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/__init__.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.IPersonalTab.onStopAnimations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPersonalTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/__init__.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController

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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "getCardState", 
    "getCardType", 
    "getIcon", 
    "getId", 
    "getInventoryCount", 
    "getName", 
    "getNation", 
    "getNewAmount", 
    "getRestrictions", 
    "getRestrictionsType", 
    "setCardState", 
    "setCardType", 
    "setIcon", 
    "setId", 
    "setInventoryCount", 
    "setName", 
    "setNation", 
    "setNewAmount", 
    "setRestrictions"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_card_model.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getCardState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_card_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getCardType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_card_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_card_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_card_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getInventoryCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_card_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_card_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_card_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getNewAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_card_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_card_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getRestrictionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_card_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setCardState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_card_model.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setCardType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_card_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_card_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_card_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setInventoryCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_card_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_card_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setNation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_card_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setNewAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_card_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setRestrictions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_card_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "TITLE", 
    "_PersonalDataView__fillCrewSkins", 
    "_PersonalDataView__fillDocumentCard", 
    "_PersonalDataView__fillDocuments", 
    "_PersonalDataView__fillModel", 
    "_PersonalDataView__fillSelectedCard", 
    "_PersonalDataView__fillSkinCard", 
    "_PersonalDataView__filterState", 
    "_PersonalDataView__isTankmanLocked", 
    "_PersonalDataView__onCardSelected", 
    "_PersonalDataView__onFilterStateUpdated", 
    "_PersonalDataView__onInventoryUpdate", 
    "_PersonalDataView__onMembersUpdate", 
    "_PersonalDataView__onNewCardViewed", 
    "_PersonalDataView__onResetFilters", 
    "_PersonalDataView__tankman", 
    "_PersonalDataView__unEquipCrewSkin", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_clear", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "filterPanelWidget", 
    "getTooltipData", 
    "itemsCache", 
    "lobbyContext", 
    "onChangeTankman", 
    "onStopAnimations", 
    "platoonCtrl", 
    "tankman", 
    "tankmanID", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.personal_case.IPersonalTab", 
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillCrewSkins

- Kind: method
- Signature: (self, cards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cards"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/personal_data_view.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillDocumentCard

- Kind: method
- Signature: (self, card, cardId, icon, firstname, lastname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "card", 
      "cardId", 
      "icon", 
      "firstname", 
      "lastname"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/personal_data_view.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillDocuments

- Kind: method
- Signature: (self, cards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cards"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/personal_data_view.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/personal_data_view.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillSelectedCard

- Kind: method
- Signature: (self, card)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "card"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/personal_data_view.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillSkinCard

- Kind: method
- Signature: (self, card, crewSkin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "card", 
      "crewSkin"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/personal_data_view.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__isTankmanLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/personal_data_view.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onCardSelected

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onFilterStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/personal_data_view.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onInventoryUpdate

- Kind: method
- Signature: (self, invDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invDiff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/personal_data_view.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onMembersUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/personal_data_view.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onNewCardViewed

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onResetFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/personal_data_view.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__unEquipCrewSkin

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/personal_data_view.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/personal_data_view.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/personal_data_view.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/personal_data_view.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/personal_data_view.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.getTooltipData

- Kind: method
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/personal_data_view.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.onChangeTankman

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/personal_data_view.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.onStopAnimations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/personal_data_view.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getCardList", 
    "getCardListType", 
    "getIsCardsLocked", 
    "onCardSelected", 
    "onNewCardViewed", 
    "onResetFilters", 
    "setCardList", 
    "setIsCardsLocked"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel.getCardList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel.getCardListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel.getIsCardsLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel.setCardList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel.setIsCardsLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/personal_data_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.TANKMAN_SEX

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "AVAILABLE", 
    "FEMALE", 
    "MALE", 
    "NONE", 
    "getTankmanSex"
  ], 
  "bases": []
}

### gui.impl.lobby.crew.personal_case.personal_data_view.TANKMAN_SEX.getTankmanSex

- Kind: method
- Signature: (tmanDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.TANKMAN_SEX", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tmanDescr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/items/components/crew_skins_constants.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings"
}

### gui.impl.lobby.crew.personal_case.personal_data_view.args2params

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

### gui.impl.lobby.crew.personal_case.personal_data_view.createBackportTooltipDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tooltip", 
      "isSpecial", 
      "specialAlias", 
      "specialArgs", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.getPersonalDataCardTypeSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/__init__.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.localizedFullName

- Kind: function
- Signature: (crewSkin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "crewSkin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.showDocumentChangeDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.showSkinApplyDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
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

### gui.impl.lobby.crew.personal_case.personal_data_view.wg_async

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
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.personal_data_view.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider._onProviderDataChanged (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.update (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.initialItemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider.itemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.CompoundDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinUnequip — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinUnequip._request (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinUnequip — INHERITS → gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._getFilterByPersonalDataTypeCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider._removeCurrentItemCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkinsDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin._crewSkinsConfig (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin._getDescriptor (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin._skinData (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getDescription (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getFirstName (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getFreeCount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getHistorical (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getID (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getIconID (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getIconName (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getLastName (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getLocalizedFullName (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getNation (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getNewCount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getRarity (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getSex (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getSoundSetID (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getTankmenIDs (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.getTotalCount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.inAccount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin.isNew (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.CrewSkin — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.DataCardState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.DataCardType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider._removeCurrentItemCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.DocumentsDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__onPopoverStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__onPopoverStatusChanged (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__onResetFilter (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__onSearch (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._FilterPanelWidget__onUpdateFilter (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.applyStateToModel (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.hasAppliedFilters (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.refreshAmountInfo (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.resetState (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.updateAmountInfo (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.updateFilterToggleCounter (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.updateHasDiscountAlert (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.updatePopoverGroupSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget — DECLARES_PROPERTY → gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterPanelWidget — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterState._clear (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterState._reinitState (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.clear (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.update (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterState — DECLARES_PROPERTY → gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.searchString (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterState — DECLARES_PROPERTY → gui.impl.lobby.crew.personal_case.personal_data_view.FilterState.state (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.FilterState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.GenderRestrictionsLocales — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPersonalTab — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPersonalTab.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPersonalTab — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPersonalTab.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPersonalTab — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getCardState (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getCardType (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getId (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getInventoryCount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getName (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getNation (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getNewAmount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getRestrictions (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.getRestrictionsType (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setCardState (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setCardType (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setId (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setInventoryCount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setName (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setNation (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setNewAmount (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel.setRestrictions (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataCardModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel.getCardList (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel.getCardListType (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel.getIsCardsLocked (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel.setCardList (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel.setIsCardsLocked (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillCrewSkins (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillDocumentCard (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillDocuments (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillSelectedCard (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__fillSkinCard (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__isTankmanLocked (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onCardSelected (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onFilterStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onNewCardViewed (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__onResetFilters (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._PersonalDataView__unEquipCrewSkin (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._clear (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_PROPERTY → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — DECLARES_PROPERTY → gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — INHERITS → gui.impl.lobby.crew.personal_case.IPersonalTab (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.PersonalDataView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.TANKMAN_SEX — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.TANKMAN_SEX.getTankmanSex (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.personal_case.personal_data_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.personal_data_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.personal_case.personal_data_view — IMPORTS → gui.shared.gui_items.Tankman (Runtime module namespace reference)
- gui.impl.lobby.crew.personal_case.personal_data_view — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.crew.personal_case.personal_data_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.personal_case.personal_data_view — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.impl.lobby.crew.personal_case.personal_data_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:00Z | runtime_introspection | Read-only REPL inventory: 324 symbols and 320 relationships.
