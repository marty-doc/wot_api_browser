# gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter runtime API

- Module: gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:52Z
- Symbols: 358
- Resources: 0

## Runtime symbols

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "AccountSettings", 
    "BECOME_ELITE_VEHICLES_WATCHED", 
    "GUINode", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IItemsCache", 
    "ItemsActionsFactory", 
    "ModulesModel", 
    "ModulesSubPresenter", 
    "ModulesTreeViewDumper", 
    "NODE_STATE", 
    "NODE_STATE_FLAGS", 
    "R", 
    "ResearchItemDisplayModel", 
    "ResearchItemModel", 
    "ResearchItemsData", 
    "SubPresenterBase", 
    "TOOLTIPS_CONSTANTS", 
    "TTListenerDecorator", 
    "VehPostProgressionEntryPointTooltip", 
    "VehicleMechanicModel", 
    "absolute_import", 
    "args2params", 
    "createBackportTooltipDecorator", 
    "createTooltipData", 
    "dependency", 
    "dumpers", 
    "events", 
    "fillIntsArray", 
    "g_currentPreviewVehicle", 
    "needToShowCounter", 
    "showVehPostProgressionView", 
    "showVehicleHubModules", 
    "typing", 
    "updateViewedItems"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings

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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.BECOME_ELITE_VEHICLES_WATCHED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GUINode(id, state, unlockProps)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "id", 
    "state", 
    "unlockProps"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GUINode object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GUINode object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode.unlockProps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUI_ITEM_TYPE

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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "season", 
      "modeId", 
      "tabId", 
      "source", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "areaId", 
      "slotId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "style", 
      "vehCD", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback", 
      "season", 
      "modeId", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache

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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "fieldModificationModel", 
    "getCurrentResearchItems", 
    "getCurrentResearchItemsType", 
    "getFieldModificationModelType", 
    "getPrevResearchItems", 
    "getPrevResearchItemsType", 
    "getResearchItems", 
    "getResearchItemsType", 
    "onBuyAndInstallItem", 
    "onInstallItem", 
    "onSellItem", 
    "onUnlockItem", 
    "onVehicleChange", 
    "setCurrentResearchItems", 
    "setPrevResearchItems", 
    "setResearchItems"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.fieldModificationModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getCurrentResearchItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getCurrentResearchItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getFieldModificationModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getPrevResearchItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getPrevResearchItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getResearchItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getResearchItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.setCurrentResearchItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.setPrevResearchItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.setResearchItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "_ModulesSubPresenter__buyAndInstallItem", 
    "_ModulesSubPresenter__changeVehicle", 
    "_ModulesSubPresenter__fillResearchItemDisplayModel", 
    "_ModulesSubPresenter__fillResearchItemModel", 
    "_ModulesSubPresenter__fillResearchModels", 
    "_ModulesSubPresenter__getNodesToUpdate", 
    "_ModulesSubPresenter__installItem", 
    "_ModulesSubPresenter__onBuyVehicleWindowClosed", 
    "_ModulesSubPresenter__onEliteWindowClosed", 
    "_ModulesSubPresenter__onPostProgression", 
    "_ModulesSubPresenter__onVehicleBecomeElite", 
    "_ModulesSubPresenter__onVehicleBecomeUnlock", 
    "_ModulesSubPresenter__sellItem", 
    "_ModulesSubPresenter__unlockItem", 
    "_ModulesSubPresenter__updateFieldModification", 
    "_ModulesSubPresenter__updateResearchItemsMap", 
    "_ModulesSubPresenter__updateVehTypeXP", 
    "_c11nService", 
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_onSyncCompleted", 
    "_subscribe", 
    "_unsubscribe", 
    "clearSelectedNation", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getTooltipData", 
    "initialize", 
    "invalidateBlueprintMode", 
    "invalidateBlueprints", 
    "invalidateCredits", 
    "invalidateDiscounts", 
    "invalidateElites", 
    "invalidateFreeXP", 
    "invalidateGold", 
    "invalidateInventory", 
    "invalidatePrbState", 
    "invalidateRent", 
    "invalidateRestore", 
    "invalidateUnlocks", 
    "invalidateVTypeXP", 
    "invalidateVehCompare", 
    "invalidateVehLocks", 
    "invalidateVehPostProgression", 
    "invalidateVehicleCollectorState", 
    "invalidateWalletStatus", 
    "isUnlockShowed", 
    "redraw", 
    "setVehicleHubCtx", 
    "updateResearchItems", 
    "vehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__buyAndInstallItem

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__changeVehicle

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__fillResearchItemDisplayModel

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__fillResearchItemModel

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__fillResearchModels

- Kind: method
- Signature: (self, data, researchItemsModel, researchItemsMap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "data", 
      "researchItemsModel", 
      "researchItemsMap"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__getNodesToUpdate

- Kind: method
- Signature: (self, invalidationResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invalidationResult"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__installItem

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__onBuyVehicleWindowClosed

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__onEliteWindowClosed

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__onPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__onVehicleBecomeElite

- Kind: method
- Signature: (self, elite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "elite"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__onVehicleBecomeUnlock

- Kind: method
- Signature: (self, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlocks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__sellItem

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__unlockItem

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__updateFieldModification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__updateResearchItemsMap

- Kind: method
- Signature: (self, invalidationResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invalidationResult"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__updateVehTypeXP

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._onSyncCompleted

- Kind: method
- Signature: (self, _, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.clearSelectedNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.initialize

- Kind: method
- Signature: (self, vhCtx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vhCtx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateBlueprintMode

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateBlueprints

- Kind: method
- Signature: (self, blueprints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "blueprints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateCredits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateDiscounts

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateElites

- Kind: method
- Signature: (self, elites)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "elites"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateFreeXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateGold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateInventory

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidatePrbState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateRent

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateRestore

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateUnlocks

- Kind: method
- Signature: (self, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlocks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateVTypeXP

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateVehCompare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateVehLocks

- Kind: method
- Signature: (self, locks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "locks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateVehPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateVehicleCollectorState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateWalletStatus

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.isUnlockShowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.redraw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.setVehicleHubCtx

- Kind: method
- Signature: (self, vhCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vhCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.updateResearchItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesTreeViewDumper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getItemData", 
    "_itemsCache"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesTreeViewDumper._getItemData

- Kind: method
- Signature: (self, node, rootItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesTreeViewDumper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "node", 
      "rootItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "canTradeIn", 
    "canTradeOff", 
    "change2Unlocked", 
    "changeLast2Buy", 
    "hasBlueprints", 
    "inInventory", 
    "isActionVehicle", 
    "isAnnouncement", 
    "isAvailable2Buy", 
    "isAvailable2Sell", 
    "isAvailable2Unlock", 
    "isBuyForCredits", 
    "isBuyForGold", 
    "isCollectible", 
    "isCollectibleActionVehicle", 
    "isInstalled", 
    "isNext2Unlock", 
    "isPremium", 
    "isRentAvailable", 
    "isRentalOver", 
    "isRestoreAvailable", 
    "isUnlocked", 
    "isVehicleCanBeChanged", 
    "isWasInBattle", 
    "printStates", 
    "remove", 
    "removeIfHas", 
    "setNext2Unlock"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.add

- Kind: method
- Signature: (cls, state, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "state", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.addIfNot

- Kind: method
- Signature: (cls, state, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "state", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.canTradeIn

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.canTradeOff

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.change2Unlocked

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.changeLast2Buy

- Kind: method
- Signature: (cls, state, isLast2Buy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "state", 
      "isLast2Buy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.hasBlueprints

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.inInventory

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isActionVehicle

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isAnnouncement

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isAvailable2Buy

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isAvailable2Sell

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isAvailable2Unlock

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isBuyForCredits

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isBuyForGold

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isCollectible

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isCollectibleActionVehicle

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isInstalled

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isNext2Unlock

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isPremium

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isRentAvailable

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isRentalOver

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isRestoreAvailable

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isUnlocked

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isVehicleCanBeChanged

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isWasInBattle

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.printStates

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.remove

- Kind: method
- Signature: (cls, state, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "state", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.removeIfHas

- Kind: method
- Signature: (cls, state, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "state", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.setNext2Unlock

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "ACTION", 
    "ANNOUNCEMENT", 
    "AUTO_UNLOCKED", 
    "BLUEPRINT", 
    "CAN_SELL", 
    "CAN_TRADE_IN", 
    "CAN_TRADE_OFF", 
    "COLLECTIBLE", 
    "COLLECTIBLE_ACTION", 
    "DASHED", 
    "ELITE", 
    "ENOUGH_MONEY", 
    "ENOUGH_XP", 
    "HAS_TECH_TREE_EVENT", 
    "INSTALLED", 
    "IN_INVENTORY", 
    "LAST_2_BUY", 
    "LOCKED", 
    "NEXT_2_UNLOCK", 
    "NOT_CLICKABLE", 
    "PREMIUM", 
    "PURCHASE_DISABLED", 
    "RENT_AVAILABLE", 
    "RESTORE_AVAILABLE", 
    "SELECTED", 
    "TECH_TREE_EVENT_DISCOUNT_ONLY", 
    "UNLOCKED", 
    "VEHICLE_CAN_BE_CHANGED", 
    "VEHICLE_IN_RENT", 
    "VEHICLE_RENTAL_IS_OVER", 
    "WAS_IN_BATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getLevel", 
    "getPath", 
    "getPathType", 
    "getRenderer", 
    "setId", 
    "setLevel", 
    "setPath", 
    "setRenderer"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_display_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_display_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_display_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.getPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_display_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.getPathType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_display_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.getRenderer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_display_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_display_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_display_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.setPath

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_display_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.setRenderer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_display_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "_initialize", 
    "getAutoUnlocked", 
    "getEarnedXp", 
    "getHasEnoughCurrency", 
    "getHasEnoughXP", 
    "getId", 
    "getImage", 
    "getIsDisabled", 
    "getIsDiscountedPrice", 
    "getIsDiscountedXp", 
    "getIsElite", 
    "getIsInInventory", 
    "getIsInstalled", 
    "getIsResearched", 
    "getLevel", 
    "getMechanics", 
    "getMechanicsType", 
    "getPath", 
    "getPathType", 
    "getPriceAmount", 
    "getPriceCurrency", 
    "getPrimaryClass", 
    "getRenderer", 
    "getRequiredXp", 
    "getState", 
    "getUrgentIds", 
    "getUrgentIdsType", 
    "getUserName", 
    "setAutoUnlocked", 
    "setEarnedXp", 
    "setHasEnoughCurrency", 
    "setHasEnoughXP", 
    "setId", 
    "setImage", 
    "setIsDisabled", 
    "setIsDiscountedPrice", 
    "setIsDiscountedXp", 
    "setIsElite", 
    "setIsInInventory", 
    "setIsInstalled", 
    "setIsResearched", 
    "setLevel", 
    "setMechanics", 
    "setPath", 
    "setPriceAmount", 
    "setPriceCurrency", 
    "setPrimaryClass", 
    "setRenderer", 
    "setRequiredXp", 
    "setState", 
    "setUrgentIds", 
    "setUserName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getAutoUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getEarnedXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getHasEnoughCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getHasEnoughXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsDiscountedPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsDiscountedXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsResearched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getMechanics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getMechanicsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getPathType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getPriceAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getPriceCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getPrimaryClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getRenderer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getRequiredXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getUrgentIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getUrgentIdsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setAutoUnlocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setEarnedXp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setHasEnoughCurrency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setHasEnoughXP

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsDiscountedPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsDiscountedXp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsInInventory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsInstalled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsResearched

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setMechanics

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setPath

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setPriceAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setPriceCurrency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setPrimaryClass

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setRenderer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setRequiredXp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setUrgentIds

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/research_item_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_ResearchItemsData__fixLevel", 
    "_ResearchItemsData__fixPath", 
    "_addTopNode", 
    "_canSell", 
    "_findNext2UnlockItems", 
    "_getAnnouncementData", 
    "_getNewCost", 
    "_getNodeData", 
    "_getNodesToInvalidate", 
    "_getRootUnlocksDescrs", 
    "_itemsCache", 
    "_loadAnnouncement", 
    "_loadAutoUnlockItems", 
    "_loadItems", 
    "_loadRoot", 
    "_loadTopLevel", 
    "_mayObtainForMoney", 
    "_moduleInstaller", 
    "_needLast2BuyFlag", 
    "_rootCD", 
    "_setModuleInstaller", 
    "clear", 
    "clearRootCD", 
    "getNationID", 
    "getRootCD", 
    "getRootItem", 
    "getRootNode", 
    "getTopLevel", 
    "getTopLevelByItemCD", 
    "getUrgentIds", 
    "invalidateHovered", 
    "invalidateInstalled", 
    "invalidateItem", 
    "invalidateUnlocks", 
    "invalidateVehicleCollectorState", 
    "isInstallItemsEnabled", 
    "isRedrawNodes", 
    "load", 
    "setRootCD"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._ResearchItemsData__fixLevel

- Kind: method
- Signature: (self, itemTypeID, path, maxPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "path", 
      "maxPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._ResearchItemsData__fixPath

- Kind: method
- Signature: (self, itemTypeID, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._addTopNode

- Kind: method
- Signature: (self, nodeCD, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nodeCD", 
      "node"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._canSell

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1017, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._findNext2UnlockItems

- Kind: method
- Signature: (self, nodes_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodes_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._getAnnouncementData

- Kind: method
- Signature: (self, nodeCD, path, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "nodeCD", 
      "path", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._getNewCost

- Kind: method
- Signature: (self, vehicleCD, level, oldCost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "level", 
      "oldCost"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._getNodeData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "nodeCD", 
      "rootItem", 
      "guiItem", 
      "unlockStats", 
      "unlockProps", 
      "path", 
      "level", 
      "topLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._getNodesToInvalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 941, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._getRootUnlocksDescrs

- Kind: method
- Signature: (self, rootItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rootItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._loadAnnouncement

- Kind: method
- Signature: (self, rootItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rootItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._loadAutoUnlockItems

- Kind: method
- Signature: (self, rootItem, unlockStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rootItem", 
      "unlockStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._loadItems

- Kind: method
- Signature: (self, rootItem, unlockStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rootItem", 
      "unlockStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._loadRoot

- Kind: method
- Signature: (self, rootItem, unlockStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rootItem", 
      "unlockStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._loadTopLevel

- Kind: method
- Signature: (self, rootItem, unlockStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rootItem", 
      "unlockStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._mayObtainForMoney

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1004, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._needLast2BuyFlag

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1032, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._setModuleInstaller

- Kind: method
- Signature: (cls, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "full"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.clearRootCD

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getNationID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getRootCD

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getRootItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getRootNode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getTopLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getTopLevelByItemCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getUrgentIds

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 821, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.invalidateHovered

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.invalidateInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.invalidateItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.invalidateUnlocks

- Kind: method
- Signature: (self, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlocks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.invalidateVehicleCollectorState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 918, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.isInstallItemsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.isRedrawNodes

- Kind: method
- Signature: (self, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlocks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.setRootCD

- Kind: method
- Signature: (cls, cd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "cd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SubPresenterBase__vhCtx", 
    "_itemsCache", 
    "currentVehicle", 
    "initialize", 
    "setVehicleHubCtx", 
    "vehicleHubCtx"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase.currentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase.initialize

- Kind: method
- Signature: (self, vhCtx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vhCtx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/sub_presenter_base.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase.setVehicleHubCtx

- Kind: method
- Signature: (self, vhCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vhCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/sub_presenter_base.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase.vehicleHubCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TTListenerDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_blueprints", 
    "_items", 
    "_prbListener", 
    "_rent", 
    "_restore", 
    "_stats", 
    "_wallet", 
    "startListen", 
    "stopListen"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.listeners._Listener"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TTListenerDecorator.startListen

- Kind: method
- Signature: (self, page)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TTListenerDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "page"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/listeners.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TTListenerDecorator.stopListen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TTListenerDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/listeners.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_VehPostProgressionEntryPointTooltip__getStatus", 
    "_VehPostProgressionEntryPointTooltip__itemsCache", 
    "_VehPostProgressionEntryPointTooltip__parentScreen", 
    "_VehPostProgressionEntryPointTooltip__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip._VehPostProgressionEntryPointTooltip__getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/veh_post_progression_entry_point_tooltip.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "parentScreen"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/veh_post_progression_entry_point_tooltip.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "MIN_SPECIAL_PRIORITY", 
    "_initialize", 
    "getHasVideo", 
    "getName", 
    "getPriority", 
    "getRank", 
    "setHasVideo", 
    "setName", 
    "setPriority", 
    "setRank"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.getHasVideo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.getRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.setHasVideo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.setPriority

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.setRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.args2params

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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.createBackportTooltipDecorator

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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.createTooltipData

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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.fillIntsArray

- Kind: function
- Signature: (numbers, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "numbers", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.needToShowCounter

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/helpers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.showVehPostProgressionView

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

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.showVehicleHubModules

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "intCD", 
      "vehicleStrCD", 
      "style", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 3006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.updateViewedItems

- Kind: function
- Signature: (vehIntCD=, vehicle=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehIntCD", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/module_upd_available_helper.py", 
    "first_line": 104, 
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

- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode._asdict (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode._make (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode._replace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode.id (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode.state (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode.unlockProps (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getCurrentResearchItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getCurrentResearchItemsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getFieldModificationModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getPrevResearchItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getPrevResearchItemsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getResearchItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getResearchItemsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.setCurrentResearchItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.setPrevResearchItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.setResearchItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.fieldModificationModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__buyAndInstallItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__changeVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__fillResearchItemDisplayModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__fillResearchItemModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__fillResearchModels (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__getNodesToUpdate (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__installItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__onBuyVehicleWindowClosed (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__onEliteWindowClosed (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__onPostProgression (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__onVehicleBecomeElite (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__onVehicleBecomeUnlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__sellItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__unlockItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__updateFieldModification (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__updateResearchItemsMap (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__updateVehTypeXP (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._subscribe (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.clearSelectedNation (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateBlueprintMode (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateBlueprints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateCredits (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateDiscounts (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateElites (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateFreeXP (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateGold (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateInventory (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidatePrbState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateRent (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateRestore (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateUnlocks (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateVTypeXP (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateVehCompare (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateVehLocks (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateVehPostProgression (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateVehicleCollectorState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateWalletStatus (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.redraw (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.setVehicleHubCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.updateResearchItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.isUnlockShowed (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.vehicle (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter — INHERITS → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesTreeViewDumper — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesTreeViewDumper._getItemData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesTreeViewDumper — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE_FLAGS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.add (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.addIfNot (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.canTradeIn (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.canTradeOff (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.change2Unlocked (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.changeLast2Buy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.hasBlueprints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.inInventory (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isActionVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isAnnouncement (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isAvailable2Buy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isAvailable2Sell (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isAvailable2Unlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isBuyForCredits (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isBuyForGold (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isCollectible (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isCollectibleActionVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isNext2Unlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isPremium (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isRentAvailable (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isRentalOver (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isRestoreAvailable (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isUnlocked (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isVehicleCanBeChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isWasInBattle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.printStates (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.remove (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.removeIfHas (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.setNext2Unlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.getId (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.getPath (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.getPathType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.getRenderer (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.setId (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.setPath (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.setRenderer (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getAutoUnlocked (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getEarnedXp (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getHasEnoughCurrency (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getHasEnoughXP (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getId (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getImage (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsDiscountedPrice (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsDiscountedXp (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsElite (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsInInventory (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsResearched (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getMechanics (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getMechanicsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getPath (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getPathType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getPriceAmount (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getPriceCurrency (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getPrimaryClass (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getRenderer (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getRequiredXp (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getUrgentIds (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getUrgentIdsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getUserName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setAutoUnlocked (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setEarnedXp (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setHasEnoughCurrency (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setHasEnoughXP (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setId (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setImage (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsDiscountedPrice (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsDiscountedXp (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsElite (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsInInventory (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsResearched (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setMechanics (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setPath (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setPriceAmount (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setPriceCurrency (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setPrimaryClass (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setRenderer (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setRequiredXp (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setUrgentIds (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setUserName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._ResearchItemsData__fixLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._ResearchItemsData__fixPath (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._addTopNode (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._canSell (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._findNext2UnlockItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._getAnnouncementData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._getNewCost (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._getNodeData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._getNodesToInvalidate (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._getRootUnlocksDescrs (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._loadAnnouncement (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._loadAutoUnlockItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._loadItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._loadRoot (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._loadTopLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._mayObtainForMoney (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._needLast2BuyFlag (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._setModuleInstaller (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.clearRootCD (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getNationID (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getRootCD (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getRootItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getRootNode (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getTopLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getTopLevelByItemCD (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getUrgentIds (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.invalidateHovered (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.invalidateInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.invalidateItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.invalidateUnlocks (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.invalidateVehicleCollectorState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.isInstallItemsEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.isRedrawNodes (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.load (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.setRootCD (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase.initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase.setVehicleHubCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase.currentVehicle (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase.vehicleHubCtx (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TTListenerDecorator — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TTListenerDecorator.startListen (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TTListenerDecorator — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TTListenerDecorator.stopListen (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TTListenerDecorator — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.listeners._Listener (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip._VehPostProgressionEntryPointTooltip__getStatus (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.getHasVideo (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.getName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.getPriority (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.getRank (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.setHasVideo (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.setName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.setPriority (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.setRank (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter — IMPORTS → gui.Scaleform.daapi.view.lobby.techtree.dumpers (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:52Z | runtime_introspection | Read-only REPL inventory: 358 symbols and 353 relationships.
