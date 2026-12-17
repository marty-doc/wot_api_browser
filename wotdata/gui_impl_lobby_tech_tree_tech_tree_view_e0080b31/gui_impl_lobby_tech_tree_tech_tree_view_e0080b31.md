# gui.impl.lobby.tech_tree.tech_tree_view runtime API

- Module: gui.impl.lobby.tech_tree.tech_tree_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:57Z
- Symbols: 324
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tech_tree.tech_tree_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "AccountSettings", 
    "BackportContextMenuWindow", 
    "BackportTooltipWindow", 
    "BaseStateObserver", 
    "Event", 
    "GUINode", 
    "ILobbyContext", 
    "IRoutableView", 
    "IVehicleComparisonBasket", 
    "LobbySubViewEnv", 
    "NATIONS_VISITED", 
    "NODE_STATE", 
    "NODE_STATE_FLAGS", 
    "NationEnum", 
    "NationTreeData", 
    "R", 
    "SelectedNation", 
    "SubstateRouter", 
    "TECHTREE_SOUND_SPACE", 
    "TOOLTIPS_CONSTANTS", 
    "TTListenerDecorator", 
    "TechTreeView", 
    "TechTreeViewModel", 
    "TechTreeWindow", 
    "TechtreeState", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "_NationTreeViewDumper", 
    "_TechTreeStatesObserver", 
    "_VEHICLE_URL_FILTER_PARAM", 
    "_getVehCDs", 
    "_logger", 
    "args2params", 
    "createContextMenuData", 
    "createTooltipData", 
    "dependency", 
    "dumpers", 
    "fillStringsArray", 
    "first", 
    "g_techTreeDP", 
    "getLobbyStateMachine", 
    "getLogger", 
    "getPremiumVehiclesUrl", 
    "hasCollectibleVehicles", 
    "json", 
    "nations", 
    "shared_events", 
    "showVehicleHubModules", 
    "typing", 
    "visitor"
  ]
}

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings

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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BackportContextMenuWindow__appLoader", 
    "_BackportContextMenuWindow__contextMenuData", 
    "_BackportContextMenuWindow__contextMenuHideHandler", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.BackportTooltipWindow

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

### gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "stateEntered", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.GUINode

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

### gui.impl.lobby.tech_tree.tech_tree_view.GUINode._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.GUINode", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.GUINode._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GUINode object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.GUINode", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.GUINode._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GUINode object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.GUINode", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.GUINode.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.GUINode"
}

### gui.impl.lobby.tech_tree.tech_tree_view.GUINode.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.GUINode"
}

### gui.impl.lobby.tech_tree.tech_tree_view.GUINode.unlockProps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.GUINode"
}

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext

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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.IRoutableView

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

### gui.impl.lobby.tech_tree.tech_tree_view.IRoutableView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IRoutableView", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket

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

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.addVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.addVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.applyNewParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket"
}

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.isReadyToAdd

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.maxVehiclesToCompare

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket"
}

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.removeAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.LobbySubViewEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.impl.lobby.tech_tree.tech_tree_view.NATIONS_VISITED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE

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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.add

- Kind: method
- Signature: (cls, state, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.addIfNot

- Kind: method
- Signature: (cls, state, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.canTradeIn

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.canTradeOff

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.change2Unlocked

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.changeLast2Buy

- Kind: method
- Signature: (cls, state, isLast2Buy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.hasBlueprints

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.inInventory

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isActionVehicle

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isAnnouncement

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isAvailable2Buy

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isAvailable2Sell

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isAvailable2Unlock

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isBuyForCredits

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isBuyForGold

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isCollectible

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isCollectibleActionVehicle

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isInstalled

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isNext2Unlock

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isPremium

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isRentAvailable

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isRentalOver

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isRestoreAvailable

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isUnlocked

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isVehicleCanBeChanged

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isWasInBattle

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.printStates

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.remove

- Kind: method
- Signature: (cls, state, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.removeIfHas

- Kind: method
- Signature: (cls, state, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.setNext2Unlock

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE_FLAGS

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

### gui.impl.lobby.tech_tree.tech_tree_view.NationEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CHINA", 
    "CZECHOSLOVAKIA", 
    "FRANCE", 
    "GERMANY", 
    "ITALY", 
    "JAPAN", 
    "POLAND", 
    "SWEDEN", 
    "UK", 
    "USA", 
    "USSR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_NationTreeData__isInInventory", 
    "_canSell", 
    "_change2Unlocked", 
    "_change2UnlockedByCD", 
    "_changeNext2Unlock", 
    "_changePreviouslyUnlockedByCD", 
    "_findActionNode", 
    "_findSelectedNode", 
    "_makeAnnouncementNode", 
    "_makeRealExposedNode", 
    "_needLast2BuyFlag", 
    "clear", 
    "getRootItem", 
    "invalidateUnlocks", 
    "invalidateXpCosts", 
    "load"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
  ]
}

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._NationTreeData__isInInventory

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._canSell

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._change2Unlocked

- Kind: method
- Signature: (self, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "node"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._change2UnlockedByCD

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._changeNext2Unlock

- Kind: method
- Signature: (self, nodeCD, unlockProps, unlockStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "nodeCD", 
      "unlockProps", 
      "unlockStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._changePreviouslyUnlockedByCD

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._findActionNode

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._findSelectedNode

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._makeAnnouncementNode

- Kind: method
- Signature: (node, displayInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "node", 
      "displayInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._makeRealExposedNode

- Kind: method
- Signature: (self, node, guiItem, unlockStats, displayInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "node", 
      "guiItem", 
      "unlockStats", 
      "displayInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._needLast2BuyFlag

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData", 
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
    "first_line": 1331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData.getRootItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData.invalidateUnlocks

- Kind: method
- Signature: (self, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlocks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData.invalidateXpCosts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nationID", 
      "override"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SelectedNation__index", 
    "byDefault", 
    "clear", 
    "getIndex", 
    "getName", 
    "select"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation.byDefault

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation.clear

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation.getIndex

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation.getName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation.select

- Kind: method
- Signature: (cls, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter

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

### gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.TECHTREE_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.tech_tree.tech_tree_view.TOOLTIPS_CONSTANTS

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

### gui.impl.lobby.tech_tree.tech_tree_view.TTListenerDecorator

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

### gui.impl.lobby.tech_tree.tech_tree_view.TTListenerDecorator.startListen

- Kind: method
- Signature: (self, page)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TTListenerDecorator", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.TTListenerDecorator.stopListen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TTListenerDecorator", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_TechTreeView__cmpBasket", 
    "_TechTreeView__fillNodeOverrides", 
    "_TechTreeView__fillTechTreeNodes", 
    "_TechTreeView__fullUpdateOfViewModel", 
    "_TechTreeView__getCollectableVehiclesSate", 
    "_TechTreeView__invalidateAllCurrencies", 
    "_TechTreeView__lobbyContext", 
    "_TechTreeView__onAddToCompare", 
    "_TechTreeView__onInitNation", 
    "_TechTreeView__onOpenAboutVehicle", 
    "_TechTreeView__onOpenCollectableVehicles", 
    "_TechTreeView__onOpenPremiumShop", 
    "_TechTreeView__onSwitchNation", 
    "_TechTreeView__updateAllNodeOverrides", 
    "_TechTreeView__updateCollectableVehiclesState", 
    "_TechTreeView__updateNodeOverrides", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoaded", 
    "_onLoading", 
    "clearSelectedNation", 
    "createContextMenu", 
    "createToolTip", 
    "getRouterModel", 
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
    "redraw", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__fillNodeOverrides

- Kind: method
- Signature: (self, vm, nodeOverridesDump)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vm", 
      "nodeOverridesDump"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__fillTechTreeNodes

- Kind: method
- Signature: (self, vm, techTreeNodesDump)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vm", 
      "techTreeNodesDump"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__fullUpdateOfViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__getCollectableVehiclesSate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__invalidateAllCurrencies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onAddToCompare

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onInitNation

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onOpenAboutVehicle

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onOpenCollectableVehicles

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onOpenPremiumShop

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onSwitchNation

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__updateAllNodeOverrides

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__updateCollectableVehiclesState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__updateNodeOverrides

- Kind: method
- Signature: (self, nodesToUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodesToUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.clearSelectedNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateBlueprintMode

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateBlueprints

- Kind: method
- Signature: (self, blueprints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "blueprints"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateCredits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateDiscounts

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateElites

- Kind: method
- Signature: (self, elites)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "elites"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateFreeXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateGold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateInventory

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidatePrbState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateRent

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateRestore

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateUnlocks

- Kind: method
- Signature: (self, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlocks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateVTypeXP

- Kind: method
- Signature: (self, xps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xps"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateVehCompare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateVehLocks

- Kind: method
- Signature: (self, locks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "locks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateVehPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateVehicleCollectorState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateWalletStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.redraw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_initialize", 
    "getAvailableNations", 
    "getAvailableNationsType", 
    "getCollectableVehiclesAvailable", 
    "getFirstHighlightedLevel", 
    "getNodeOverrides", 
    "getNodeOverridesType", 
    "getRouterType", 
    "getSelectedNation", 
    "getShowWelcomeAnimation", 
    "getTechTreeNodes", 
    "getTechTreeNodesType", 
    "onAddToCompare", 
    "onOpenAboutVehicle", 
    "onOpenCollectableVehicles", 
    "onOpenPremiumShop", 
    "router", 
    "setAvailableNations", 
    "setCollectableVehiclesAvailable", 
    "setFirstHighlightedLevel", 
    "setNodeOverrides", 
    "setSelectedNation", 
    "setShowWelcomeAnimation", 
    "setTechTreeNodes"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tech_tree/tech_tree_view_model.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getAvailableNations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tech_tree/tech_tree_view_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getAvailableNationsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tech_tree/tech_tree_view_model.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getCollectableVehiclesAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tech_tree/tech_tree_view_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getFirstHighlightedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tech_tree/tech_tree_view_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getNodeOverrides

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tech_tree/tech_tree_view_model.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getNodeOverridesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tech_tree/tech_tree_view_model.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getRouterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tech_tree/tech_tree_view_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getSelectedNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tech_tree/tech_tree_view_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getShowWelcomeAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tech_tree/tech_tree_view_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getTechTreeNodes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tech_tree/tech_tree_view_model.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getTechTreeNodesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tech_tree/tech_tree_view_model.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.router

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setAvailableNations

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tech_tree/tech_tree_view_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setCollectableVehiclesAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tech_tree/tech_tree_view_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setFirstHighlightedLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tech_tree/tech_tree_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setNodeOverrides

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tech_tree/tech_tree_view_model.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setSelectedNation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tech_tree/tech_tree_view_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setShowWelcomeAnimation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tech_tree/tech_tree_view_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setTechTreeNodes

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tech_tree/tech_tree_view_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeWindow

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

### gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_targetsTechtreeState", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/states.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState._targetsTechtreeState

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/states.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/states.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/states.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/states.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl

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

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings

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

### gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings"
}

### gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings"
}

### gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings"
}

### gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings"
}

### gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings"
}

### gui.impl.lobby.tech_tree.tech_tree_view.WindowFlags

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

### gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl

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

### gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl"
}

### gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl", 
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

### gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl"
}

### gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getNodeOverrides", 
    "_getTechTreeNodes", 
    "clear", 
    "dump"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.dumpers._BaseDumper"
  ]
}

### gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper._getNodeOverrides

- Kind: method
- Signature: (self, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "node"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper._getTechTreeNodes

- Kind: method
- Signature: (self, node, nodeRows)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "node", 
      "nodeRows"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "full"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper.dump

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view._VEHICLE_URL_FILTER_PARAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.tech_tree.tech_tree_view._getVehCDs

- Kind: function
- Signature: (invalidationResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "invalidationResult"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.tech_tree.tech_tree_view.args2params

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

### gui.impl.lobby.tech_tree.tech_tree_view.createContextMenuData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "contextMenuType", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.createTooltipData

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

### gui.impl.lobby.tech_tree.tech_tree_view.fillStringsArray

- Kind: function
- Signature: (strings, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "strings", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.getLobbyStateMachine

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

### gui.impl.lobby.tech_tree.tech_tree_view.getLogger

- Kind: function
- Signature: (name=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.getPremiumVehiclesUrl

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/shop_helpers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.hasCollectibleVehicles

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/backports.functools-lru-cache-1.6.4/backports/functools_lru_cache.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tech_tree.tech_tree_view.showVehicleHubModules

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver.clear (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver.onEnterState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver.onExitState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.GUINode — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.GUINode._asdict (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.GUINode — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.GUINode._make (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.GUINode — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.GUINode._replace (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.GUINode — DECLARES_PROPERTY → gui.impl.lobby.tech_tree.tech_tree_view.GUINode.id (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.GUINode — DECLARES_PROPERTY → gui.impl.lobby.tech_tree.tech_tree_view.GUINode.state (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.GUINode — DECLARES_PROPERTY → gui.impl.lobby.tech_tree.tech_tree_view.GUINode.unlockProps (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.GUINode — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.IRoutableView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.IRoutableView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IRoutableView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.LobbySubViewEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE_FLAGS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.add (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.addIfNot (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.canTradeIn (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.canTradeOff (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.change2Unlocked (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.changeLast2Buy (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.hasBlueprints (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.inInventory (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isActionVehicle (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isAnnouncement (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isAvailable2Buy (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isAvailable2Sell (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isAvailable2Unlock (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isBuyForCredits (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isBuyForGold (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isCollectible (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isCollectibleActionVehicle (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isInstalled (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isNext2Unlock (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isPremium (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isRentAvailable (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isRentalOver (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isRestoreAvailable (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isUnlocked (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isVehicleCanBeChanged (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isWasInBattle (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.printStates (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.remove (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.removeIfHas (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.setNext2Unlock (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.NationEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._NationTreeData__isInInventory (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._canSell (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._change2Unlocked (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._change2UnlockedByCD (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._changeNext2Unlock (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._changePreviouslyUnlockedByCD (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._findActionNode (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._findSelectedNode (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._makeAnnouncementNode (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._makeRealExposedNode (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._needLast2BuyFlag (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData.clear (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData.getRootItem (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData.invalidateUnlocks (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData.invalidateXpCosts (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData.load (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation.byDefault (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation.clear (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation.getIndex (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation.getName (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation.select (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter.fini (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter.init (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter.isObservingState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter.onEnterState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.TTListenerDecorator — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TTListenerDecorator.startListen (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TTListenerDecorator — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TTListenerDecorator.stopListen (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TTListenerDecorator — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.listeners._Listener (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getAvailableNations (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getAvailableNationsType (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getCollectableVehiclesAvailable (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getFirstHighlightedLevel (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getNodeOverrides (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getNodeOverridesType (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getRouterType (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getSelectedNation (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getShowWelcomeAnimation (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getTechTreeNodes (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getTechTreeNodesType (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setAvailableNations (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setCollectableVehiclesAvailable (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setFirstHighlightedLevel (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setNodeOverrides (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setSelectedNation (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setShowWelcomeAnimation (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setTechTreeNodes (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — DECLARES_PROPERTY → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.router (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__fillNodeOverrides (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__fillTechTreeNodes (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__fullUpdateOfViewModel (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__getCollectableVehiclesSate (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__invalidateAllCurrencies (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onAddToCompare (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onInitNation (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onOpenAboutVehicle (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onOpenCollectableVehicles (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onOpenPremiumShop (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onSwitchNation (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__updateAllNodeOverrides (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__updateCollectableVehiclesState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__updateNodeOverrides (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._finalize (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._getEvents (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.clearSelectedNation (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateBlueprintMode (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateBlueprints (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateCredits (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateDiscounts (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateElites (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateFreeXP (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateGold (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateInventory (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidatePrbState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateRent (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateRestore (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateUnlocks (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateVTypeXP (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateVehCompare (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateVehLocks (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateVehPostProgression (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateVehicleCollectorState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateWalletStatus (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.redraw (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — DECLARES_PROPERTY → gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView — INHERITS → gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState._targetsTechtreeState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState.registerStates (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper._getNodeOverrides (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper._getTechTreeNodes (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper.clear (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper.dump (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.dumpers._BaseDumper (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver.clear (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver — DECLARES_METHOD → gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver.onEnterState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tech_tree.tech_tree_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.tech_tree.tech_tree_view — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.lobby.tech_tree.tech_tree_view — IMPORTS → frameworks_common.state_machine.visitor (Runtime module namespace reference)
- gui.impl.lobby.tech_tree.tech_tree_view — IMPORTS → gui.Scaleform.daapi.view.lobby.techtree.dumpers (Runtime module namespace reference)
- gui.impl.lobby.tech_tree.tech_tree_view — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.tech_tree.tech_tree_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tech_tree.tech_tree_view — IMPORTS → json (Runtime module namespace reference)
- gui.impl.lobby.tech_tree.tech_tree_view — IMPORTS → nations (Runtime module namespace reference)
- gui.impl.lobby.tech_tree.tech_tree_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:57Z | runtime_introspection | Read-only REPL inventory: 324 symbols and 321 relationships.
