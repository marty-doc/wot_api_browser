# gui.impl.lobby.vehicle_hub.vehicle_hub_main_view runtime API

- Module: gui.impl.lobby.vehicle_hub.vehicle_hub_main_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:56Z
- Symbols: 295
- Resources: 0

## Runtime symbols

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "AccountSettings", 
    "BackportTooltipWindow", 
    "BigWorld", 
    "CameraRelatedEvents", 
    "CollectorVehicleConsts", 
    "ComparisonModel", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "IRentalsController", 
    "IRoutableView", 
    "IVehicleComparisonBasket", 
    "MenuItemModel", 
    "OrderedDict", 
    "PresentersMap", 
    "R", 
    "RS_PDATA_KEY", 
    "ResearchPurchaseSubPresenter", 
    "StateIdsObserver", 
    "SubModelInfo", 
    "SubstateRouter", 
    "TOOLTIPS_CONSTANTS", 
    "VEHICLE_TAGS", 
    "VIEWED_MODULES_SECTION", 
    "VehicleBuyEvent", 
    "VehicleHubCharacteristicsPresenter", 
    "VehicleHubCtx", 
    "VehicleHubMainView", 
    "VehicleHubViewModel", 
    "VehicleHubWalletPresenter", 
    "VehicleHubWindow", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "_REQUIRED_TAGS", 
    "_VehicleHubStatesObserver", 
    "absolute_import", 
    "armorInspectorConfigSchema", 
    "createTooltipData", 
    "dependency", 
    "events", 
    "fillVehicleInfo", 
    "g_currentPreviewVehicle", 
    "g_eventBus", 
    "g_playerEvents", 
    "g_tankActiveCamouflage", 
    "getLobbyStateMachine", 
    "getVehicleResearchInfo", 
    "itervalues", 
    "namedtuple", 
    "partial", 
    "replaceNoneKwargsModel", 
    "typing"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings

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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.CameraRelatedEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.CollectorVehicleConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COLLECTOR_MEDAL_PREFIX", 
    "COLLECTOR_VEHICLES_TAG", 
    "CONFIG_NAME", 
    "IS_ENABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CAN_NOT_COMPARE", 
    "DISABLED_FULL_BASKET", 
    "DISABLED_ON_SERVER", 
    "ENABLED", 
    "_initialize", 
    "getStatus", 
    "onAddToComparison", 
    "setStatus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/comparison_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/comparison_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel.setStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/comparison_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.EVENT_BUS_SCOPE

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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.GUI_ITEM_TYPE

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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache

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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "filterRentPackages", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "onRentChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController.filterRentPackages

- Kind: method
- Signature: (self, rentPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentPrices"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController.getRentPackagesInfo

- Kind: method
- Signature: (self, rentPrices, currentRentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rentPrices", 
      "currentRentInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController.getRentPriceOfPackage

- Kind: method
- Signature: (self, vehicle, rentType, packageID, package)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicle", 
      "rentType", 
      "packageID", 
      "package"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRoutableView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRoutableView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRoutableView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/routable_view.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.addVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCompactDesr", 
      "initParameters"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.addVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.applyNewParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "index", 
      "vehicle", 
      "crewLvl", 
      "crewSkills", 
      "selectedShellIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "getter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.isReadyToAdd

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.maxVehiclesToCompare

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.removeAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getCounter", 
    "getTabName", 
    "setCounter", 
    "setTabName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/menu_item_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel.getCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/menu_item_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel.getTabName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/menu_item_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel.setCounter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/menu_item_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel.setTabName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/menu_item_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict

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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_PresentersMap__loadArmor", 
    "_PresentersMap__loadModules", 
    "_PresentersMap__loadOverview", 
    "_PresentersMap__loadStats", 
    "_PresentersMap__loadVehSkillTree", 
    "_PresentersMap__makeSubModel", 
    "_PresentersMap__tryToLoadPresenter", 
    "clear", 
    "itervalues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__loadArmor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/presenters_map.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__loadModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/presenters_map.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__loadOverview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/presenters_map.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__loadStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/presenters_map.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__loadVehSkillTree

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/presenters_map.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__makeSubModel

- Kind: method
- Signature: (viewAlias, loader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "viewAlias", 
      "loader"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/presenters_map.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__tryToLoadPresenter

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/presenters_map.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/presenters_map.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/presenters_map.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.RS_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_ResearchPurchaseSubPresenter__fillResearchPurchase", 
    "_ResearchPurchaseSubPresenter__fillViewModel", 
    "_ResearchPurchaseSubPresenter__isHeroTank", 
    "_ResearchPurchaseSubPresenter__onAction", 
    "_ResearchPurchaseSubPresenter__onLBStatusChanged", 
    "_ResearchPurchaseSubPresenter__onRestoreChanged", 
    "_ResearchPurchaseSubPresenter__onShowBlueprint", 
    "_ResearchPurchaseSubPresenter__onSyncCompleted", 
    "_ResearchPurchaseSubPresenter__onTradeInVehicleToSellSelected", 
    "_ResearchPurchaseSubPresenter__onWalletStatusChanged", 
    "_ResearchPurchaseSubPresenter__promo", 
    "_ResearchPurchaseSubPresenter__purchaseHeroTank", 
    "_ResearchPurchaseSubPresenter__setActionState", 
    "_eventsCache", 
    "_getEvents", 
    "_getListeners", 
    "_heroTanks", 
    "_lootBoxesCtrl", 
    "_restores", 
    "_tradeIn", 
    "_wallet", 
    "initialize", 
    "setVehicleHubCtx", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__fillResearchPurchase

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__isHeroTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onAction

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onLBStatusChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onRestoreChanged

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onShowBlueprint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onSyncCompleted

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onTradeInVehicleToSellSelected

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onWalletStatusChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__promo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__purchaseHeroTank

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__setActionState

- Kind: method
- Signature: (self, actionState, actionStateReason, veh, vehPrice, currency, money, shop, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "actionState", 
      "actionStateReason", 
      "veh", 
      "vehPrice", 
      "currency", 
      "money", 
      "shop", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter.initialize

- Kind: method
- Signature: (self, vhCtx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vhCtx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter.setVehicleHubCtx

- Kind: method
- Signature: (self, vhCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vhCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.StateIdsObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_stateIDs", 
    "getStateIDs", 
    "isObservingState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.StateIdsObserver.getStateIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.StateIdsObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.StateIdsObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.StateIdsObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_SubModelInfo(ID, presenter)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ID", 
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "presenter"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo.ID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _SubModelInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _SubModelInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo.presenter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fini", 
    "init", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.TOOLTIPS_CONSTANTS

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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VEHICLE_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VIEWED_MODULES_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleBuyEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "VEHICLE_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getComparator", 
    "_getIsOpened", 
    "_getParamTooltips", 
    "_isAdditionalValueEnabled", 
    "_isExtraParamEnabled"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsPresenter"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter._getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_characteristics_presenter.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter._getIsOpened

- Kind: method
- Signature: (self, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_characteristics_presenter.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter._getParamTooltips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_characteristics_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter._isAdditionalValueEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_characteristics_presenter.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter._isExtraParamEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_characteristics_presenter.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehicleHubCtx(intCD, vehicleStrCD, style, outfit)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "intCD", 
    "outfit", 
    "style", 
    "vehicleStrCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleHubCtx object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleHubCtx object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx", 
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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx.outfit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx.style

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx.vehicleStrCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "_VehicleHubMainView__clearAllSubPresenters", 
    "_VehicleHubMainView__comparisonBasket", 
    "_VehicleHubMainView__disabledTabs", 
    "_VehicleHubMainView__getMenuItems", 
    "_VehicleHubMainView__getUnviewedResearchedModulesCount", 
    "_VehicleHubMainView__getVehSkillTreeVisibility", 
    "_VehicleHubMainView__itemsCache", 
    "_VehicleHubMainView__onAccountSettingsChanging", 
    "_VehicleHubMainView__onAddToComparison", 
    "_VehicleHubMainView__onClientUpdate", 
    "_VehicleHubMainView__onInventoryUpdate", 
    "_VehicleHubMainView__onMouseOver3dScene", 
    "_VehicleHubMainView__onMoveSpace", 
    "_VehicleHubMainView__onNavigationChanged", 
    "_VehicleHubMainView__onRentChange", 
    "_VehicleHubMainView__onResize", 
    "_VehicleHubMainView__onTradeOffSelectedChanged", 
    "_VehicleHubMainView__onVehCompareBasketChanged", 
    "_VehicleHubMainView__onVehicleBecomeElite", 
    "_VehicleHubMainView__onVehicleHubCtxChanged", 
    "_VehicleHubMainView__onVehsLockUpdate", 
    "_VehicleHubMainView__registerSubModels", 
    "_VehicleHubMainView__rentals", 
    "_VehicleHubMainView__setCommonInfo", 
    "_VehicleHubMainView__switchSubView", 
    "_VehicleHubMainView__updateComparisonInfo", 
    "_VehicleHubMainView__updateMenuItems", 
    "_VehicleHubMainView__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getChildComponents", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "currentPresenter", 
    "getRouterModel", 
    "stateExited", 
    "vehicleCtx", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__clearAllSubPresenters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__disabledTabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__getMenuItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__getUnviewedResearchedModulesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__getVehSkillTreeVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onAccountSettingsChanging

- Kind: method
- Signature: (self, key, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onAddToComparison

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onClientUpdate

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onInventoryUpdate

- Kind: method
- Signature: (self, invDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onMouseOver3dScene

- Kind: method
- Signature: (args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onMoveSpace

- Kind: method
- Signature: (args=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onNavigationChanged

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onRentChange

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onResize

- Kind: method
- Signature: (args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onTradeOffSelectedChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onVehCompareBasketChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onVehicleBecomeElite

- Kind: method
- Signature: (self, elite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "elite"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onVehicleHubCtxChanged

- Kind: method
- Signature: (self, vhCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vhCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onVehsLockUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__registerSubModels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__setCommonInfo

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__switchSubView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tabName", 
      "vhCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__updateComparisonInfo

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__updateMenuItems

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.currentPresenter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.stateExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.vehicleCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ARMOR", 
    "MODULES", 
    "OVERVIEW", 
    "STATS", 
    "VEH_SKILL_TREE", 
    "_initialize", 
    "armorModel", 
    "comparisonModel", 
    "getArmorModelType", 
    "getComparisonModelType", 
    "getMenuItems", 
    "getMenuItemsType", 
    "getModulesModelType", 
    "getOverviewModelType", 
    "getResearchPurchaseModelType", 
    "getRouterType", 
    "getStatsModelType", 
    "getVehSkillTreeModelType", 
    "getVehicleInfoModelType", 
    "modulesModel", 
    "onMouseOver3dScene", 
    "onMoveSpace", 
    "onResize", 
    "overviewModel", 
    "researchPurchaseModel", 
    "router", 
    "setMenuItems", 
    "statsModel", 
    "vehSkillTreeModel", 
    "vehicleInfoModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.armorModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.comparisonModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getArmorModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getComparisonModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getMenuItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getMenuItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getModulesModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getOverviewModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getResearchPurchaseModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getRouterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getStatsModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getVehSkillTreeModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getVehicleInfoModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.modulesModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.overviewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.researchPurchaseModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.router

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.setMenuItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/vehicle_hub_view_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.statsModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.vehSkillTreeModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.vehicleInfoModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubWalletPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.page.wallet_presenter.WalletPresenter"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view._VehicleHubStatesObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_VehicleHubStatesObserver__itemsCache", 
    "_VehicleHubStatesObserver__setupPreviewTank", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.StateIdsObserver"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view._VehicleHubStatesObserver._VehicleHubStatesObserver__setupPreviewTank

- Kind: method
- Signature: (self, vhCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view._VehicleHubStatesObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vhCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view._VehicleHubStatesObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view._VehicleHubStatesObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.createTooltipData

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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.fillVehicleInfo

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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.g_currentPreviewVehicle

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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.g_tankActiveCamouflage

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_vehTypeDescrToSeason", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.active_vehicle.ActiveVehicleSeasonType"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.getLobbyStateMachine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.getVehicleResearchInfo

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
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.replaceNoneKwargsModel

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
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 6, 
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

- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.CollectorVehicleConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel.getStatus (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel.setStatus (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.Event — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.Event.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController.filterRentPackages (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRoutableView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRoutableView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRoutableView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel.getCounter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel.getTabName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel.setCounter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel.setTabName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__loadArmor (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__loadModules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__loadOverview (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__loadStats (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__loadVehSkillTree (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__makeSubModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__tryToLoadPresenter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap.itervalues (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__fillResearchPurchase (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__fillViewModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onLBStatusChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onRestoreChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onShowBlueprint (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onTradeInVehicleToSellSelected (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onWalletStatusChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__purchaseHeroTank (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__setActionState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter.setVehicleHubCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__isHeroTank (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__promo (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter — INHERITS → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.StateIdsObserver — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.StateIdsObserver.getStateIDs (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.StateIdsObserver — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.StateIdsObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.StateIdsObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo._asdict (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo._make (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo._replace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo.ID (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo.presenter (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter.isObservingState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter.onEnterState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VEHICLE_TAGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleBuyEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter._getComparator (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter._getIsOpened (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter._getParamTooltips (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter._isAdditionalValueEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter._isExtraParamEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter — INHERITS → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsPresenter (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx._asdict (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx._make (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx._replace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx.intCD (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx.outfit (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx.style (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx.vehicleStrCD (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__clearAllSubPresenters (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__getMenuItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__getUnviewedResearchedModulesCount (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__getVehSkillTreeVisibility (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onAccountSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onAddToComparison (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onClientUpdate (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onMouseOver3dScene (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onMoveSpace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onNavigationChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onRentChange (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onResize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onTradeOffSelectedChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onVehCompareBasketChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onVehicleBecomeElite (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onVehicleHubCtxChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onVehsLockUpdate (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__registerSubModels (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__setCommonInfo (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__switchSubView (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__updateComparisonInfo (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__updateMenuItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._getListeners (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.stateExited (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__disabledTabs (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__vehicle (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.currentPresenter (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.vehicleCtx (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView — INHERITS → gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getArmorModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getComparisonModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getMenuItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getMenuItemsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getModulesModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getOverviewModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getResearchPurchaseModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getRouterType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getStatsModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getVehSkillTreeModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getVehicleInfoModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.setMenuItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.armorModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.comparisonModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.modulesModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.overviewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.researchPurchaseModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.router (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.statsModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.vehSkillTreeModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.vehicleInfoModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubWalletPresenter — INHERITS → gui.impl.lobby.page.wallet_presenter.WalletPresenter (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view._VehicleHubStatesObserver — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view._VehicleHubStatesObserver._VehicleHubStatesObserver__setupPreviewTank (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view._VehicleHubStatesObserver — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view._VehicleHubStatesObserver.onEnterState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view._VehicleHubStatesObserver — INHERITS → frameworks_common.state_machine.observers.StateIdsObserver (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view — EXPOSES_RUNTIME_INSTANCE → gui.active_vehicle.ActiveVehicleSeasonType (Instance found in module global namespace)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:56Z | runtime_introspection | Read-only REPL inventory: 295 symbols and 291 relationships.
