# gui.impl.lobby.crew.tankman_container_view runtime API

- Module: gui.impl.lobby.crew.tankman_container_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:03Z
- Symbols: 238
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.tankman_container_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "AccountSettings", 
    "BaseCrewView", 
    "CREW_SKINS_VIEWED", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "IGuiLoader", 
    "IItemsCache", 
    "IPersonalTab", 
    "IS_FROM_ESCAPE_PARAM", 
    "NAMES", 
    "NO_SLOT", 
    "NO_TANKMAN", 
    "OrderedDict", 
    "PersonalDataView", 
    "PersonalFileView", 
    "R", 
    "REQ_CRITERIA", 
    "ServiceRecordView", 
    "TABS", 
    "TabsId", 
    "TankmanContainerTabModel", 
    "TankmanContainerView", 
    "TankmanContainerViewModel", 
    "VehicleSkillPreviewParamsPresenter", 
    "ViewFlags", 
    "ViewSettings", 
    "dependency", 
    "fillVehicleInfo", 
    "g_currentVehicle", 
    "showChangeCrewMember", 
    "typing"
  ]
}

### gui.impl.lobby.crew.tankman_container_view.AccountSettings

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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.AccountSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.BaseCrewView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_onLoading", 
    "_setBackButtonLabel", 
    "_updateViewModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
  ]
}

### gui.impl.lobby.crew.tankman_container_view.BaseCrewView._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.BaseCrewView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.BaseCrewView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.BaseCrewView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.tankman_container_view.BaseCrewView._setBackButtonLabel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.BaseCrewView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.BaseCrewView._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.BaseCrewView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.CREW_SKINS_VIEWED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tankman_container_view.GUI_ITEM_TYPE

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

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader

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

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader"
}

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader", 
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

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader"
}

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader", 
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

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader"
}

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader"
}

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader"
}

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader"
}

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader"
}

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader"
}

### gui.impl.lobby.crew.tankman_container_view.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IGuiLoader"
}

### gui.impl.lobby.crew.tankman_container_view.IItemsCache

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

### gui.impl.lobby.crew.tankman_container_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IItemsCache"
}

### gui.impl.lobby.crew.tankman_container_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IItemsCache", 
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

### gui.impl.lobby.crew.tankman_container_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IItemsCache", 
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

### gui.impl.lobby.crew.tankman_container_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IItemsCache"
}

### gui.impl.lobby.crew.tankman_container_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IItemsCache", 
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

### gui.impl.lobby.crew.tankman_container_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IItemsCache", 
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

### gui.impl.lobby.crew.tankman_container_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IItemsCache"
}

### gui.impl.lobby.crew.tankman_container_view.IPersonalTab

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

### gui.impl.lobby.crew.tankman_container_view.IPersonalTab.onChangeTankman

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IPersonalTab", 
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

### gui.impl.lobby.crew.tankman_container_view.IPersonalTab.onStopAnimations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.IPersonalTab", 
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

### gui.impl.lobby.crew.tankman_container_view.IS_FROM_ESCAPE_PARAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tankman_container_view.NO_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.tankman_container_view.NO_TANKMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.tankman_container_view.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.tankman_container_view.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView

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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillCrewSkins

- Kind: method
- Signature: (self, cards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillDocumentCard

- Kind: method
- Signature: (self, card, cardId, icon, firstname, lastname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillDocuments

- Kind: method
- Signature: (self, cards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillSelectedCard

- Kind: method
- Signature: (self, card)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillSkinCard

- Kind: method
- Signature: (self, card, crewSkin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__isTankmanLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onCardSelected

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onFilterStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onInventoryUpdate

- Kind: method
- Signature: (self, invDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onMembersUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onNewCardViewed

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onResetFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__unEquipCrewSkin

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView.getTooltipData

- Kind: method
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView.onChangeTankman

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView.onStopAnimations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView", 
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

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

### gui.impl.lobby.crew.tankman_container_view.PersonalDataView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalDataView"
}

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "TITLE", 
    "_PersonalFileView__appLoader", 
    "_PersonalFileView__clearAnimationData", 
    "_PersonalFileView__hasPendingRefresh", 
    "_PersonalFileView__isAnimationShowing", 
    "_PersonalFileView__onDisconnected", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_finalize", 
    "_getComponents", 
    "_getContext", 
    "_getEvents", 
    "_getInteractionControllerCls", 
    "hideContent", 
    "itemsCache", 
    "onChangeTankman", 
    "onStopAnimations", 
    "refresh", 
    "setAnimationInProgress", 
    "showContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ContainerBase", 
    "gui.impl.lobby.crew.personal_case.IPersonalTab", 
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView._PersonalFileView__clearAnimationData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skipped"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView._PersonalFileView__onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView._getComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView._getContext

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView._getInteractionControllerCls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView.hideContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView.onChangeTankman

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView.onStopAnimations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView.setAnimationInProgress

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView.showContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.PersonalFileView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.PersonalFileView"
}

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.ServiceRecordView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "TITLE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_getComponents", 
    "_getContext", 
    "_getInteractionControllerCls", 
    "createToolTipContent", 
    "onChangeTankman", 
    "onStopAnimations", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ContainerBase", 
    "gui.impl.lobby.crew.personal_case.IPersonalTab", 
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.tankman_container_view.ServiceRecordView._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ServiceRecordView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/service_record/service_record_view.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.ServiceRecordView._getComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ServiceRecordView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/service_record/service_record_view.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.ServiceRecordView._getContext

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ServiceRecordView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/service_record/service_record_view.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.tankman_container_view.ServiceRecordView._getInteractionControllerCls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ServiceRecordView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/service_record/service_record_view.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.ServiceRecordView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ServiceRecordView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/service_record/service_record_view.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.ServiceRecordView.onChangeTankman

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ServiceRecordView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/service_record/service_record_view.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.ServiceRecordView.onStopAnimations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ServiceRecordView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/service_record/service_record_view.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.ServiceRecordView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ServiceRecordView"
}

### gui.impl.lobby.crew.tankman_container_view.TABS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OrderedDict__hardroot", 
      "type": "BWAutoImport._Link"
    }, 
    {
      "name": "_OrderedDict__root", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_OrderedDict__map", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "BWAutoImport.OrderedDict"
}

### gui.impl.lobby.crew.tankman_container_view.TabsId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "PERSONAL_DATA", 
    "PERSONAL_FILE", 
    "SERVICE_RECORD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getCounter", 
    "getId", 
    "getTitle", 
    "setCounter", 
    "setId", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_container_tab_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.getCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_container_tab_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_container_tab_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_container_tab_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.setCounter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_container_tab_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_container_tab_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_container_tab_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "_TankmanContainerView__changeTab", 
    "_TankmanContainerView__createTab", 
    "_TankmanContainerView__getNewSkinsAmount", 
    "_TankmanContainerView__onAccountSettingsChanging", 
    "_TankmanContainerView__selectTankman", 
    "_TankmanContainerView__stopAnimations", 
    "_TankmanContainerView__updateNewSkinsCounter", 
    "_TankmanContainerView__updateTabs", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_activeTab", 
    "_createdTabs", 
    "_fillViewModel", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_isAnimationEnabled", 
    "_isContentHidden", 
    "_onClose", 
    "_onEmptySlotAutoSelect", 
    "_onEmptySlotClick", 
    "_onFocus", 
    "_onLoading", 
    "_onSkinsUpdate", 
    "_onTabChange", 
    "_onTankmanSlotAutoSelect", 
    "_onTankmanSlotClick", 
    "_setBackButtonLabel", 
    "_setWidgets", 
    "_tankmanInvID", 
    "currentTabId", 
    "gui", 
    "itemsCache", 
    "onTabChanged", 
    "paramsView", 
    "setAnimationInProgress", 
    "toggleContentVisibility", 
    "updateTTCWithSkillName", 
    "updateTabId", 
    "updateTankmanId", 
    "vehicleID", 
    "viewModel", 
    "widgetAutoSelectSlot"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewView"
  ]
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__changeTab

- Kind: method
- Signature: (self, tabID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__createTab

- Kind: method
- Signature: (self, tabId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__getNewSkinsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__onAccountSettingsChanging

- Kind: method
- Signature: (self, key, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__selectTankman

- Kind: method
- Signature: (self, tankmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanInvID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__stopAnimations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__updateNewSkinsCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__updateTabs

- Kind: method
- Signature: (self, tankmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanInvID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onEmptySlotAutoSelect

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onEmptySlotClick

- Kind: method
- Signature: (self, tankmanID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onSkinsUpdate

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onTabChange

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onTankmanSlotAutoSelect

- Kind: method
- Signature: (self, tankmanInvID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanInvID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onTankmanSlotClick

- Kind: method
- Signature: (self, tankmanInvID, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanInvID", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._setBackButtonLabel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._setWidgets

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.currentTabId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.setAnimationInProgress

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.toggleContentVisibility

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.updateTTCWithSkillName

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.updateTabId

- Kind: method
- Signature: (self, tabID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.updateTankmanId

- Kind: method
- Signature: (self, tankmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanInvID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView"
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.widgetAutoSelectSlot

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getBackButtonLabel", 
    "getBackground", 
    "getCurrentTabId", 
    "getNation", 
    "getTabs", 
    "getTabsType", 
    "getVehicleInfoType", 
    "onTabChange", 
    "setBackButtonLabel", 
    "setBackground", 
    "setCurrentTabId", 
    "setNation", 
    "setTabs", 
    "vehicleInfo"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.base_crew_view_model.BaseCrewViewModel"
  ]
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_container_view_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getBackButtonLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_container_view_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getBackground

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_container_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getCurrentTabId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_container_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_container_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_container_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_container_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getVehicleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_container_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.setBackButtonLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_container_view_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.setBackground

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_container_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.setCurrentTabId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_container_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.setNation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_container_view_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.setTabs

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_container_view_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.vehicleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel"
}

### gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getComparator", 
    "_isAdditionalValueEnabled", 
    "_isExtraParamEnabled", 
    "updateForSkill"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter"
  ]
}

### gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter._getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/vehicle_params_view.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter._isAdditionalValueEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/vehicle_params_view.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter._isExtraParamEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/vehicle_params_view.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter.updateForSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skillNames", 
      "highlightedSkills"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/vehicle_params_view.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.ViewFlags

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

### gui.impl.lobby.crew.tankman_container_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ViewFlags", 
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

### gui.impl.lobby.crew.tankman_container_view.ViewSettings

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

### gui.impl.lobby.crew.tankman_container_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ViewSettings", 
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

### gui.impl.lobby.crew.tankman_container_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ViewSettings"
}

### gui.impl.lobby.crew.tankman_container_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ViewSettings"
}

### gui.impl.lobby.crew.tankman_container_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ViewSettings"
}

### gui.impl.lobby.crew.tankman_container_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ViewSettings"
}

### gui.impl.lobby.crew.tankman_container_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tankman_container_view.ViewSettings"
}

### gui.impl.lobby.crew.tankman_container_view.fillVehicleInfo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehInfo", 
      "vehicle", 
      "separateIGRTag", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/vehicle_helper.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tankman_container_view.g_currentVehicle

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

### gui.impl.lobby.crew.tankman_container_view.showChangeCrewMember

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "slotIdx", 
      "vehicleInvID", 
      "parentLayoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1089, 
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

- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.BaseCrewView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.BaseCrewView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.BaseCrewView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.BaseCrewView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.BaseCrewView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.BaseCrewView._setBackButtonLabel (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.BaseCrewView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.BaseCrewView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.BaseCrewView — INHERITS → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.IPersonalTab — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.IPersonalTab.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.IPersonalTab — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.IPersonalTab.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.IPersonalTab — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillCrewSkins (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillDocumentCard (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillDocuments (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillSelectedCard (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__fillSkinCard (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__isTankmanLocked (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onCardSelected (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onFilterStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onNewCardViewed (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__onResetFilters (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView._PersonalDataView__unEquipCrewSkin (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView._clear (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalDataView.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.PersonalDataView.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.PersonalDataView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — INHERITS → gui.impl.lobby.crew.personal_case.IPersonalTab (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.PersonalDataView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalFileView._PersonalFileView__clearAnimationData (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalFileView._PersonalFileView__onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalFileView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalFileView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalFileView._getComponents (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalFileView._getContext (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalFileView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalFileView._getInteractionControllerCls (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalFileView.hideContent (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalFileView.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalFileView.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalFileView.refresh (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalFileView.setAnimationInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.PersonalFileView.showContent (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.PersonalFileView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView — INHERITS → gui.impl.lobby.container_views.base.components.ContainerBase (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView — INHERITS → gui.impl.lobby.crew.personal_case.IPersonalTab (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.PersonalFileView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.ServiceRecordView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.ServiceRecordView._getComponents (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.ServiceRecordView._getContext (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.ServiceRecordView._getInteractionControllerCls (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.ServiceRecordView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.ServiceRecordView.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.ServiceRecordView.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.ServiceRecordView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView — INHERITS → gui.impl.lobby.container_views.base.components.ContainerBase (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView — INHERITS → gui.impl.lobby.crew.personal_case.IPersonalTab (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.ServiceRecordView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.TabsId — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.getCounter (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.getId (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.setCounter (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.setId (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerTabModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getBackButtonLabel (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getBackground (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getCurrentTabId (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getNation (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getTabs (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.getVehicleInfoType (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.setBackButtonLabel (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.setBackground (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.setCurrentTabId (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.setNation (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.setTabs (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel.vehicleInfo (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.common.base_crew_view_model.BaseCrewViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__changeTab (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__createTab (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__getNewSkinsAmount (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__onAccountSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__selectTankman (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__stopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__updateNewSkinsCounter (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._TankmanContainerView__updateTabs (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onClose (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onEmptySlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onEmptySlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onFocus (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onSkinsUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onTabChange (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onTankmanSlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._onTankmanSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._setBackButtonLabel (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView._setWidgets (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.setAnimationInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.toggleContentVisibility (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.updateTTCWithSkillName (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.updateTabId (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.updateTankmanId (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.widgetAutoSelectSlot (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.currentTabId (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.TankmanContainerView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.TankmanContainerView — INHERITS → gui.impl.lobby.crew.base_crew_view.BaseCrewView (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter._getComparator (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter._isAdditionalValueEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter._isExtraParamEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter.updateForSkill (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.VehicleSkillPreviewParamsPresenter — INHERITS → gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.tankman_container_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tankman_container_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tankman_container_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tankman_container_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tankman_container_view — EXPOSES_RUNTIME_INSTANCE → BWAutoImport.OrderedDict (Instance found in module global namespace)
- gui.impl.lobby.crew.tankman_container_view — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.crew.tankman_container_view — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.lobby.crew.tankman_container_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.tankman_container_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:03Z | runtime_introspection | Read-only REPL inventory: 238 symbols and 240 relationships.
